"""Sequência autorizada sem interação, mantendo auditorias e snapshots próprios."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4

import reservas_farma
from network_session import session_scope
from recompra import atomic_json, read_review
from recompra_lock import execution_file_lock
from recompra_review_audit import incomplete_query_summary
from runtime_profile import scoped_path as profile_path
from runtime_profile import segment

ROOT = Path(__file__).resolve().parents[1]


def pending_publications():
    from ds_backend.client import Client
    from ds_backend.contract import StorageError
    from project_paths import load_private_settings

    client = Client.from_settings(load_private_settings())
    try:
        pending = client.info.get("pending")
        if not isinstance(pending, list) or not all(
            isinstance(row, dict)
            and isinstance(row.get("id"), str) and row["id"]
            and isinstance(row.get("purpose"), str) and row["purpose"]
            for row in pending
        ):
            raise StorageError("DS_RESPOSTA_NAO_CONFIRMADA_RETOMAR")
        return [{"id": row["id"], "purpose": row["purpose"]} for row in pending]
    finally:
        client.close()


def run_step(
    arguments: list[str], *, root: Path, log: Path, full_sync: bool = False
) -> int:
    env = dict(os.environ)
    # O modo escolhido prevalece sobre variáveis de cargas anteriores;
    # o Analytics final continua incremental mesmo na sequência completa.
    for name in ("FORCE_FULL_SYNC", "FULL_SYNC_QUARTER"):
        env.pop(name, None)
    if full_sync:
        env["FORCE_FULL_SYNC"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUNBUFFERED"] = "1"
    with log.open("a", encoding="utf-8") as output:
        with subprocess.Popen(
            [sys.executable, *arguments],
            cwd=root,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        ) as process:
            if process.stdout is None:
                raise RuntimeError("Saída do processo indisponível.")
            for line in process.stdout:
                output.write(line)
                output.flush()
                print(line, end="", flush=True)
            return process.wait()


@contextmanager
def reservas_da_execucao(esperados):
    reservas = (reservas_farma.conferir(esperados) if esperados is not None
                else reservas_farma.carregar(segment()))
    chave = reservas_farma.AMBIENTE_SHA
    anterior = os.environ.get(chave)
    os.environ[chave] = reservas.sha256
    try:
        yield reservas
    finally:
        if anterior is None:
            os.environ.pop(chave, None)
        else:
            os.environ[chave] = anterior


def execute(root: Path = ROOT, *, runner=run_step, full: bool = False, reservas_esperadas=None) -> int:
    run_id = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ_") + uuid4().hex[:8]
    from runtime_profile import scoped_path

    directory = root / scoped_path("logs") / "noturno" / run_id
    directory.mkdir(parents=True, mode=0o700)
    summary = {
        "execucao": run_id,
        "inicio_utc": datetime.now(UTC).isoformat(),
        "modo": "completo" if full else "incremental",
        "confirmacao_humana": False,
        "status": "em_execucao",
        "fluxo_completo": False,
        "etapas": [],
    }
    summary_path = directory / "resultado.json"
    atomic_json(summary_path, summary)
    print(f"NexoFlow Noturno — relatórios: {directory}", flush=True)

    def step(name: str, arguments: list[str], *, full_sync: bool = False) -> int:
        print(f"\n[ETAPA] {name}", flush=True)
        result = runner(
            arguments, root=root, log=directory / "execucao.log", full_sync=full_sync
        )
        record = {"etapa": name, "codigo": result}
        if arguments[0] == "app/run_recompra.py" and "--review-out" in arguments:
            review_path = Path(arguments[arguments.index("--review-out") + 1])
            if review_path.is_file():
                try:
                    record["consultas_incompletas"] = incomplete_query_summary(
                        read_review(review_path)["plans"]
                    )
                except (OSError, RuntimeError, ValueError):
                    record["diagnostico_revisao"] = (
                        "Não foi possível conferir o diagnóstico; a validação da revisão continua obrigatória antes da aplicação."
                    )
        summary["etapas"].append(record)
        if result == 3 and segment() == "FARMA" and postgres:
            from ds_backend.contract import StorageError

            try:
                pending = pending_publications()
                if pending:
                    record["revisoes_pendentes"] = pending
                    for revision in pending:
                        print(f"[PENDÊNCIA] Revisão {revision['id']} ({revision['purpose']}).")
                    raise StorageError("DS_REVISAO_PENDENTE_RETOMAR")
            except (OSError, ValueError) as exc:
                record["verificacao_publicacao"] = (
                    str(exc) if isinstance(exc, StorageError) else "DS_DESTINO_INDISPONIVEL"
                )
                atomic_json(summary_path, summary)
                print(f"[ERRO] {record['verificacao_publicacao']}. Consulte o destino antes de retomar.", flush=True)
                return 1
        atomic_json(summary_path, summary)
        return result

    def run_flow() -> int:
        partial_load = False
        for name, arguments in (
            ("Check-up", ["app/run_checkup_tests.py"]),
            ("Consistência", ["app/auditar_consistencia.py"]),
            ("Conexões Weni", ["app/run_update_weni.py", "--check-only"]),
        ):
            code = step(name, arguments)
            if code:
                return code
        weni_review = str(directory / "weni_review.json")
        for name, arguments in (
            (
                "Weni: simulação e auditoria",
                ["app/run_update_weni.py", "--dry-run", "--review-out", weni_review],
            ),
            (
                "Weni: aplicação auditada",
                ["app/run_update_weni.py", "--apply", "--require-review", weni_review],
            ),
            ("Analytics: sincronização incremental", ["app/run_main.py"]),
            ("Recompra: estrutura", ["app/run_recompra.py", "--check-only"]),
        ):
            if full and arguments[0] == "app/run_update_weni.py":
                arguments.append("--full")
            if full and arguments == ["app/run_main.py"]:
                name = "Analytics: carga completa 100%"
            code = step(
                name, arguments, full_sync=full and arguments == ["app/run_main.py"]
            )
            if code == 3 and (
                arguments[0] == "app/run_main.py" or "--apply" in arguments
            ):
                partial_load = True
                print(
                    "[AVISO] Etapa aplicada com pendências isoladas; seguindo com os dados confirmados.",
                    flush=True,
                )
            elif code:
                return code
        # Uma revisão que atravessa a meia-noite precisa ser gerada novamente;
        # nunca remover os bloqueios de data ou repetir uma aplicação incerta.
        for attempt in range(2):
            review = str(directory / f"recompra_review_{attempt + 1}.json")
            for name, arguments in (
                (
                    "Recompra: simulação",
                    [
                        "app/run_recompra.py",
                        "--dry-run",
                        "--review-out",
                        review,
                    ],
                ),
                (
                    "Recompra: conferir revisão",
                    [
                        "app/run_recompra.py",
                        "--check-review",
                        "--require-review",
                        review,
                    ],
                ),
                (
                    "Recompra: aplicação auditada",
                    ["app/run_recompra.py", "--apply", "--require-review", review],
                ),
            ):
                if full and "--dry-run" in arguments:
                    arguments.append("--full")
                code = step(name, arguments)
                if code:
                    break
            if code != 4:
                break
        partial_recompra = (
            code == 3
            and arguments[0] == "app/run_recompra.py"
            and "--apply" in arguments
        )
        if code and not partial_recompra:
            return code
        if partial_recompra:
            print(
                "[AVISO] Recompra aplicada com pendências isoladas; continuando o Analytics final. Os contatos pendentes serão reconsultados na próxima carga.",
                flush=True,
            )
        analytics_code = step(
            "Analytics: refletir alterações da Recompra", ["app/run_main.py"]
        )
        summary["fluxo_completo"] = analytics_code in {0, 3}
        return analytics_code or (3 if partial_recompra or partial_load else 0)

    code = 1
    try:
        with (
            reservas_da_execucao(reservas_esperadas) as reservas,
            session_scope(),
            execution_file_lock(
                root / profile_path("logs") / "noturno.lock",
                protocol="nexoflow-noturno-v1",
                operation="NexoFlow Noturno",
            ),
        ):
            if runner is run_step:
                from proxy_config import configure_proxy

                configure_proxy()
            from ds_backend.client import backend_label, configured

            postgres = configured()
            summary["armazenamento_configurado"] = backend_label(postgres)
            print(f"Armazenamento do perfil: {summary['armazenamento_configurado']}", flush=True)
            if reservas.sha256:
                summary["reservas_farma_sha256"] = reservas.sha256
                summary["contatos_reservados"] = len(reservas.contatos)
                print(f"Reservas FARMA ativas: {len(reservas.contatos)} contatos; exclusões adiadas.", flush=True)
            if runner is run_step and not postgres:
                from ds_backend.contract import GOOGLE_SHEETS_RETIRED

                summary["motivo"] = GOOGLE_SHEETS_RETIRED
                print(
                    f"[ERRO] {GOOGLE_SHEETS_RETIRED}. Configure o PostgreSQL deste perfil para retomar.",
                    flush=True,
                )
            else:
                code = run_flow()
    except KeyboardInterrupt:
        code = 130
        print("[AVISO] Execução interrompida; confira os relatórios antes de retomar.")
    except (OSError, RuntimeError) as exc:
        print(
            f"[ERRO] Rotina noturna interrompida ({type(exc).__name__}). Consulte os logs da etapa."
        )
    finally:
        summary["status"] = (
            "concluido" if code == 0 else "parcial" if code == 3 else "interrompido"
        )
        summary["codigo"] = code
        summary["fim_utc"] = datetime.now(UTC).isoformat()
        atomic_json(summary_path, summary)
        result_label = (
            "fluxo concluído com pendências"
            if code == 3 and summary["fluxo_completo"]
            else summary["status"]
        )
        completed_steps = sum(item["codigo"] in {0, 3} for item in summary["etapas"])
        partial_steps = sum(item["codigo"] == 3 for item in summary["etapas"])
        print("\n=== Resultado NexoFlow Noturno ===", flush=True)
        print(f"Etapas concluídas: {completed_steps}", flush=True)
        print(f"Etapas com pendências: {partial_steps}", flush=True)
        if summary["fluxo_completo"] and code == 3:
            print(
                "Alterações confirmadas preservadas. Consulte os resumos de cada etapa "
                "e revalide as pendências na próxima carga.",
                flush=True,
            )
        print(
            f"[RESULTADO] {result_label} — código {code}. Relatório: {summary_path}",
            flush=True,
        )
    return code


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Weni, Analytics e Recompra sem confirmação humana."
    )
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument(
        "--incremental", action="store_true", help="executa o fluxo incremental"
    )
    modes.add_argument(
        "--full", action="store_true", help="executa carga completa 100%"
    )
    parser.add_argument("--reservas-farma", type=int, help="exige reservas FARMA com esta quantidade de contatos")
    args = parser.parse_args()
    return execute(full=args.full, reservas_esperadas=args.reservas_farma)


if __name__ == "__main__":
    raise SystemExit(main())
