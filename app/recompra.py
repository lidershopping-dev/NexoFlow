"""Recompra D+25: planos revisados, sem envio nem edição da campanha."""

from __future__ import annotations

import json
import logging
import os
import sqlite3
import tempfile
import traceback
import unicodedata
from collections import Counter, OrderedDict
from concurrent.futures import Future, ThreadPoolExecutor
from copy import deepcopy
from datetime import date, datetime, timedelta
from hashlib import sha256
from itertools import groupby, islice
from pathlib import Path
from threading import Lock
from time import monotonic, sleep
from uuid import uuid4
from zoneinfo import ZoneInfo

from requests import RequestException

import reservas_farma
from analytics import (
    _sales_order_is_valid,
    cpf_query_priority,
    get_fields,
    normalize_value,
)
from config import FARMALIDER_MAX_WORKERS, WENI_UPDATE_STATE_FILE
from farmalider_client import (
    FarmaliderAuthError,
    FarmaliderError,
    FarmaliderLookupError,
    FarmaliderUnavailableError,
)
from farmalider_customers import directory_for, prepare_customers
from farmalider_integration import (
    _positive_id,
    cpf_cadastro_status,
    resolve_contact_order,
    select_cliente_response,
    weni_customer_identity,
)
from pedido_utils import (
    business_datetime_text,
    business_order_datetime,
    is_order_cancelled,
    normalize_farmalider_order_status_code,
    normalize_farmalider_payment_code,
    parse_weni_order_list,
    serialize_pedido_products,
    serialize_weni_order_list,
)
from product_scope import is_animal_product, pharmacy_items
from purchase_checks import (
    PENDING_PURCHASE_FIELD,
    contact_pending_purchase_check,
    load_pending_purchase_checks,
    merge_purchase_checks,
    official_order_resolves_check,
    register_pending_purchase_checks,
)
from recompra_lock import state_lock
from recompra_profiles import (
    CANCEL_EXPRESSION,
    PET_LEGACY_REFUSAL_EXPRESSION,
    PET_REFUSAL_EXPRESSION,
    profile_for,
)
from recompra_review_audit import (
    GENERAL_BASE_PENDING,
    PENDING_GROUP_REMOVAL_REASON,
    has_incomplete_query,
    incomplete_query_summary,
    public_review_lines,
)
from runtime_profile import scoped_path as profile_path
from runtime_profile import segment as active_segment
from versioning import CURRENT_VERSION
from weni_client import WeniError

GROUP = "Recompra FarmaLíder"
PRODUCT_POLICY = profile_for().policy
OPT_OUT = "Opt-Out Marketing"
FLOW = "Recompra FarmaLíder D+25"
TZ = ZoneInfo("America/Belem")
DAY_EXPRESSION = '@(if(default(datetime_diff(format_date(fields.pedido_data, "YYYY-MM-DD"), today(), "D"), -1) = 25, "D25_OK", "D25_FORA"))'
REFUSAL_EXPRESSION = '@(if(or(lower(trim(fields.marketing_opt_in)) = "recusado", lower(trim(fields.marketing_opt_in)) = "não", lower(trim(fields.marketing_opt_in)) = "nao", lower(trim(fields.marketing_opt_in)) = "negado"), "MKT_RECUSADO", "MKT_SEM_RECUSA"))'
# Somente os campos essenciais ao agendamento e ao texto da campanha.
# ultimo_pedido guarda o ID oficial no FARMA; a data é sempre pedido_data.
CORE_FIELDS = {
    "pedido_data",
    "pedido_produtos",
    "pedido_id",
    "pedido_status",
    "pedido_forma_pagamento",
}


def campaign_fields(segment):
    return CORE_FIELDS | {"compra_recente" if segment == "PET" else "ultimo_pedido"}


FIELDS = campaign_fields(active_segment())
GUARD_FIELDS = CORE_FIELDS | {
    "compra_recente",
    "ultima_compra",
    "ultimo_pedido",
    "cpf",
    "nome",
    "email",
    "marketing_opt_in",
    "opt_in_marketing",
    "pedido_status",
    "pedido_forma_pagamento",
    "pedido_id",
    PENDING_PURCHASE_FIELD,
}
STATE = profile_path("logs/recompra_state.json")
REVIEW = Path("logs/recompra_review.json")
AUDIT = profile_path("logs/recompra_audit.jsonl")
REVIEW_EXPIRED_EXIT_CODE = 4
PROGRESS_LOG_EVERY_CONTACTS = 1000


class PreAdmissionConflict(RuntimeError):
    """A inclusão ainda não foi tentada; o contato precisa de nova revisão."""


class CampaignFieldsPending(RuntimeError):
    """Admissão ocorreu, mas foi removida após divergência confirmada na Weni."""

    def __init__(self, fields):
        self.fields = fields
        super().__init__(
            "Campos ou elegibilidade mudaram após a inclusão; grupo removido."
        )


class ReviewExpiredError(RuntimeError):
    """A renovação automática só é permitida antes de gravar estado ou contatos."""

    def __init__(self, review_day, current_day, *, allow_refresh=True):
        self.allow_refresh = allow_refresh
        message = (
            f"Revisão de {review_day}; dia operacional atual: {current_day} (America/Belem). "
            "Gere um novo dry-run e confirme o novo relatório."
        )
        if not allow_refresh:
            message += " A aplicação já iniciou; estado e resultados confirmados foram preservados. Confira a auditoria antes de retomar."
        super().__init__(message)


def ensure_review_current(review, now, *, allow_refresh=True):
    current_day = now.astimezone(TZ).date().isoformat()
    if review["day"] != current_day:
        raise ReviewExpiredError(
            review["day"], current_day, allow_refresh=allow_refresh
        )


class RecompraReadCache:
    """Payloads brutos por execução; uma consulta por chave em andamento.

    A seleção de identidade continua ocorrendo separadamente para cada contato.
    Nada deste cache serve como confirmação para uma execução posterior.
    """

    def __init__(self, farm, max_entries=4096):
        if max_entries < 1:
            raise ValueError("O cache precisa ter ao menos uma entrada.")
        self.farm = farm
        self.max_entries = max_entries
        self._lock = Lock()
        self._responses = OrderedDict()
        self._hits = 0
        self._misses = 0
        self._prepare_lock = Lock()
        self._prepared = False
        self._bulk_reads = 0
        self._bulk_pending = 0

    def _read(self, kind, key, fetch):
        cache_key = (kind, str(key))
        with self._lock:
            future = self._responses.get(cache_key)
            owner = future is None
            if owner:
                future = Future()
                self._responses[cache_key] = future
                self._misses += 1
            else:
                self._responses.move_to_end(cache_key)
                self._hits += 1
        if owner:
            try:
                future.set_result(fetch())
            except BaseException as exc:
                future.set_exception(exc)
                from farmalider_client import FarmaliderBadRequestError

                # HTTP 400 é definitivo para esta consulta; falhas transitórias
                # não impedem outra tentativa nesta mesma execução.
                if not isinstance(
                    exc, (FarmaliderBadRequestError, FarmaliderLookupError)
                ):
                    with self._lock:
                        if self._responses.get(cache_key) is future:
                            del self._responses[cache_key]
            finally:
                with self._lock:
                    # Não expulsar consultas em andamento: seus consumidores
                    # precisam continuar compartilhando a mesma requisição.
                    while len(self._responses) > self.max_entries:
                        candidate = next(
                            (
                                key
                                for key, response in self._responses.items()
                                if response.done()
                            ),
                            None,
                        )
                        if candidate is None:
                            break
                        del self._responses[candidate]
        return deepcopy(future.result())

    @property
    def customer_directory(self):
        return directory_for(self.farm)

    def bulk_only(self):
        from farmalider_client import FarmaliderClient

        return (
            isinstance(self.farm, FarmaliderClient)
            and self.farm.customer_segment == "FARMA"
        )

    def prepare_directory(self, expected_contacts=None):
        with self._prepare_lock:
            if self._prepared:
                return
            if self.bulk_only():
                prepare_customers(self.farm, expected_contacts, force=True)
                logging.info(
                    "Recompra FARMA: consulta geral exclusiva; dados insuficientes ficam pendentes, sem HTTP individual. Consultas do cache não representam requisições HTTP."
                )
            else:
                prepare_customers(self.farm, expected_contacts)
            self._prepared = True

    def get_cliente_by_cpf(self, cpf):
        self.prepare_directory()
        directory = self.customer_directory
        snapshot, pending = (
            directory.general_base_payload(cpf)
            if directory is not None
            else (None, "ERRO_BASE_GERAL_INCOMPLETA")
        )
        if not pending or self.bulk_only():
            with self._lock:
                self._bulk_reads += 1
                self._bulk_pending += int(bool(pending))
            if pending:
                raise FarmaliderLookupError(pending)
            return snapshot
        return self._read("cpf", cpf, lambda: self.farm.get_cliente_by_cpf(cpf))

    def get_pedido(self, order_id):
        self.prepare_directory()
        directory = self.customer_directory
        snapshot = (
            directory.order_by_id(str(order_id)) if directory is not None else None
        )
        if snapshot is not None or self.bulk_only():
            with self._lock:
                self._bulk_reads += 1
                self._bulk_pending += int(snapshot is None)
            if snapshot is None:
                raise FarmaliderLookupError("PEDIDO_NAO_CONFIRMADO_BASE_GERAL")
            return snapshot
        return self._read("pedido", order_id, lambda: self.farm.get_pedido(order_id))

    def metrics(self):
        with self._lock:
            metrics = {
                "consultas": self._misses,
                "reusos": self._hits,
                "entradas": len(self._responses),
            }
            if self.bulk_only() or self._bulk_reads:
                metrics.update(
                    leituras_base_geral=self._bulk_reads,
                    pendencias_base_geral=self._bulk_pending,
                )
            return metrics


class _ConflictingPaginationContact(dict):
    """Somente o UUID divergente, sem escolher uma das identidades recebidas."""


def iter_prioritized_contacts(contacts, *, pagination_stats=None):
    """Consolida UUIDs em disco antes de consultar qualquer identidade.

    Uma página posterior pode trazer outro cadastro para um UUID já recebido.
    Por isso a leitura completa precede as consultas, com memória limitada e
    arquivos privados removidos mesmo quando a fonte ou um consumidor falha.
    """
    stats = {
        "contatos_recebidos": 0,
        "uuids_unicos": 0,
        "duplicatas_identicas": 0,
        "repeticoes_divergentes": 0,
        "uuids_divergentes": 0,
    }
    if pagination_stats is not None:
        pagination_stats.update(stats)
    with tempfile.TemporaryDirectory(prefix="nexoflow-recompra-") as directory:
        filename = Path(directory) / "contatos.sqlite3"
        fd = os.open(filename, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)
        os.close(fd)
        database = sqlite3.connect(filename)
        try:
            database.execute("PRAGMA cache_size = -2048")
            database.execute("PRAGMA temp_store = FILE")
            database.execute(
                "CREATE TABLE contacts (uuid TEXT PRIMARY KEY, payload TEXT NOT NULL, "
                "priority INTEGER NOT NULL, position INTEGER NOT NULL, "
                "conflicted INTEGER NOT NULL DEFAULT 0)"
            )
            for position, contact in enumerate(contacts):
                uid = contact.get("uuid")
                if not isinstance(uid, str) or not uid.strip():
                    raise RuntimeError(
                        "A paginação contém contato sem UUID; nenhuma consulta iniciada."
                    )
                payload = json.dumps(
                    contact, ensure_ascii=False, sort_keys=True, separators=(",", ":")
                )
                existing = database.execute(
                    "SELECT payload, conflicted FROM contacts WHERE uuid = ?", (uid,)
                ).fetchone()
                stats["contatos_recebidos"] += 1
                if existing is None:
                    database.execute(
                        "INSERT INTO contacts (uuid, payload, priority, position) "
                        "VALUES (?, ?, ?, ?)",
                        (
                            uid,
                            payload,
                            cpf_query_priority(get_fields(contact).get("cpf")),
                            position,
                        ),
                    )
                    stats["uuids_unicos"] += 1
                elif payload == existing[0]:
                    stats["duplicatas_identicas"] += 1
                else:
                    stats["repeticoes_divergentes"] += 1
                    if not existing[1]:
                        database.execute(
                            "UPDATE contacts SET conflicted = 1 WHERE uuid = ?", (uid,)
                        )
                        stats["uuids_divergentes"] += 1
            database.commit()
            if pagination_stats is not None:
                pagination_stats.update(stats)
            logging.info(
                "Recompra: paginação consolidada | recebidos=%s | UUIDs únicos=%s | "
                "repetições idênticas=%s | UUIDs divergentes=%s.",
                stats["contatos_recebidos"],
                stats["uuids_unicos"],
                stats["duplicatas_identicas"],
                stats["uuids_divergentes"],
            )
            for uid, payload, conflicted in database.execute(
                "SELECT uuid, payload, conflicted FROM contacts "
                "ORDER BY CASE WHEN conflicted = 1 THEN 3 ELSE priority END, position"
            ):
                if conflicted:
                    yield _ConflictingPaginationContact(uuid=uid)
                else:
                    yield json.loads(payload)
        finally:
            database.close()


def http_requests(farm):
    from farmalider_client import FarmaliderClient

    return (
        farm.metrics_snapshot()["total_requests"]
        if isinstance(farm, FarmaliderClient)
        else "n/d"
    )


def build_plans(
    contacts,
    farm,
    structure,
    state,
    *,
    now=None,
    workers=FARMALIDER_MAX_WORKERS,
    pagination_stats=None,
):
    """GETs concorrentes e limitados; Weni e estado permanecem na thread principal."""
    if not 1 <= workers <= FARMALIDER_MAX_WORKERS:
        raise ValueError(f"Use de 1 a {FARMALIDER_MAX_WORKERS} consultas simultâneas.")
    now = now or now_local()
    reads = RecompraReadCache(farm)
    plans = []
    results = Counter()
    started = monotonic()

    expected_contacts = len(contacts) if isinstance(contacts, (list, tuple)) else None

    def plan_contact(contact):
        if isinstance(contact, _ConflictingPaginationContact):
            return {
                "segment": structure.get("segment", "FARMA"),
                "contact_uuid": contact["uuid"],
                "guard": guard(contact),
                "fields": {},
                "action": "",
                "reason": "CONTATO_DUPLICADO_DIVERGENTE",
                "order_resolution_status": "CONTATO_DUPLICADO_DIVERGENTE",
                "order_id": "",
                "purchase": None,
                "in_group": False,
                "event_at": "",
                "due_today": False,
                "within_window": False,
                "scheduled_future": False,
                "warnings": [
                    "O mesmo UUID veio com cadastros divergentes na paginação; "
                    "nenhuma consulta, alteração ou gravação de estado foi proposta. "
                    "Revalidar na próxima revisão."
                ],
                "campaign_products": [],
            }
        saved = _saved_with_purchase_check(state, contact["uuid"])
        if local_blocking_reason(contact, structure):
            # Uma recusa já impede a campanha independentemente do pedido;
            # a remoção não precisa consultar ou validar uma compra na API.
            return propose(contact, None, [], structure, saved, now=now)
        if not cpf_cadastro_status(get_fields(contact).get("cpf")):
            reads.prepare_directory(expected_contacts)
        try:
            order, items = _resolve_checked_contact(
                contact, reads, now.isoformat(), saved
            )
        except (FarmaliderAuthError, FarmaliderUnavailableError):
            raise
        except FarmaliderLookupError as exc:
            order, items = {"status_confirmacao": exc.code}, []
        except (FarmaliderError, RequestException):
            order, items = {"status_confirmacao": "ERRO_API"}, []
        return propose(contact, order, items, structure, saved, now=now)

    prioritized = iter_prioritized_contacts(contacts, pagination_stats=pagination_stats)
    try:
        with ThreadPoolExecutor(
            max_workers=workers, thread_name_prefix="recompra"
        ) as pool:
            # Cada fase termina antes da seguinte, inclusive as requisições que
            # estiverem em andamento. A fila tem no máximo workers * 2 contatos.
            for _, phase in groupby(
                prioritized, key=lambda c: cpf_query_priority(get_fields(c).get("cpf"))
            ):
                while batch := list(islice(phase, workers * 2)):
                    for plan in pool.map(plan_contact, batch):
                        plans.append(plan)
                        results[plan["reason"]] += 1
                        if len(plans) % PROGRESS_LOG_EVERY_CONTACTS == 0:
                            elapsed = max(monotonic() - started, 0.001)
                            logging.info(
                                "Recompra: contatos=%s; velocidade=%.1f/s; resultados=%s; cache=%s; HTTP=%s.",
                                len(plans),
                                len(plans) / elapsed,
                                dict(results),
                                reads.metrics(),
                                http_requests(farm),
                            )
    finally:
        prioritized.close()
    elapsed = max(monotonic() - started, 0.001)
    logging.info(
        "Recompra: contatos=%s; duração=%.1fs; resultados=%s; cache=%s; HTTP=%s.",
        len(plans),
        elapsed,
        dict(results),
        reads.metrics(),
        http_requests(farm),
    )
    return plans


def plan_needs_apply(plan, saved=None):
    """Inclui persistência local necessária mesmo quando não há POST."""
    saved = saved or {}
    if (
        plan["action"]
        or plan["fields"]
        or plan.get("purchase_check_resolved")
        or (plan["purchase"] and plan["purchase"] != saved.get("purchase"))
    ):
        return True
    if plan["in_group"] and plan["order_id"]:
        entry = (saved.get("orders") or {}).get(plan["order_id"], {})
        return not entry.get("admitted") or bool(entry.get("pending"))
    return False


def now_local():
    return datetime.now(TZ)


def _local_purchase_only(plan):
    return bool(
        not plan["fields"]
        and not plan["action"]
        and not plan["in_group"]
        and plan["purchase"]
        and not plan.get("purchase_check_resolved")
    )


class RecompraWriteMetrics:
    """Conta observações confirmadas, inclusive antes de conflitos posteriores."""

    def __init__(self):
        self._counts = Counter(
            contatos_com_escrita_weni=0,
            campos_enviados=0,
            inclusoes_confirmadas=0,
            remocoes_confirmadas=0,
            inclusoes_revertidas=0,
            confirmacoes_sem_escrita_weni=0,
        )
        self._contacts = set()
        self._fields = set()

    def confirm_remote(self, uid):
        self._contacts.add(uid)
        self._counts["contatos_com_escrita_weni"] = len(self._contacts)

    def observe_fields(self, uid, fields, contact):
        if not isinstance(contact, dict) or contact.get("uuid") != uid:
            return
        written = get_fields(contact)
        confirmed = {
            (uid, key)
            for key, value in fields.items()
            if field_guard(key, written.get(key)) == field_guard(key, value)
        }
        self._fields.update(confirmed)
        self._counts["campos_enviados"] = len(self._fields)
        if confirmed:
            self.confirm_remote(uid)

    def confirm_removal(self, uid, *, preventive=False):
        self.confirm_remote(uid)
        self._counts["remocoes_confirmadas"] += 1
        self._counts["inclusoes_revertidas"] += int(preventive)

    def confirm_admission(self, uid):
        self.confirm_remote(uid)
        self._counts["inclusoes_confirmadas"] += 1

    def complete_plan(self, uid):
        self._counts["confirmacoes_sem_escrita_weni"] += int(uid not in self._contacts)

    def snapshot(self):
        return dict(self._counts)


def _confirm_written_fields(weni, uid, fields, response, *, write_metrics=None):
    contact = (
        response
        if isinstance(response, dict) and response.get("uuid") == uid
        else weni.get_contact(uuid=uid)
    )
    written = get_fields(contact) if isinstance(contact, dict) else {}
    if write_metrics is not None:
        write_metrics.observe_fields(uid, fields, contact)
    missing = [
        key
        for key, value in fields.items()
        if field_guard(key, written.get(key)) != field_guard(key, value)
    ]
    if missing:
        raise PreAdmissionConflict(
            "Campos não confirmados pela Weni: " + ",".join(sorted(missing))
        )


def text(value):
    return normalize_value(value).strip()


def norm(value):
    return " ".join(
        "".join(
            c
            for c in unicodedata.normalize("NFKD", text(value))
            if not unicodedata.combining(c)
        )
        .casefold()
        .split()
    )


def refused(contact, *, segment="FARMA"):
    from business_recompra import refused_normalized

    fields = get_fields(contact)
    keys = (
        ("opt_in_marketing",)
        if segment == "PET"
        else ("marketing_opt_in", "opt_in_marketing")
    )
    return refused_normalized({key: norm(fields.get(key)) for key in keys}, segment)


def local_blocking_reason(contact, structure):
    """Bloqueios vigentes comprovados no contato; independem de nova consulta."""
    if refused(contact, segment=structure.get("segment", "FARMA")) or member(
        contact, structure["opt_out_uuid"], OPT_OUT
    ):
        return "RECUSA_MARKETING"
    cancelled = cancelled_order_reason(None, contact)
    if cancelled:
        return cancelled
    payment = text(get_fields(contact).get("pedido_forma_pagamento"))
    if payment and normalize_farmalider_payment_code(payment) not in {
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
    }:
        return "PAGAMENTO_INVALIDO"
    return ""


def cancelled_order_reason(order, contact=None):
    """Regra negativa de recompra: nunca admitir pedido cancelado.

    Aplica-se ao pedido oficial e aos campos Weni do contato. Não interpreta
    campos ausentes como status autorizado: a validação positiva ocorre depois.
    """
    if isinstance(order, dict):
        if any(
            (
                normalize_farmalider_order_status_code(order.get(key)) == "3"
                or norm(order.get(key)) in {"3.0", "cancelada"}
            )
            for key in ("farmalider_status_pedido", "pedido_status")
        ):
            return "PEDIDO_STATUS_3_CANCELADO"
        if any(
            normalize_farmalider_payment_code(order.get(key)) == "0"
            or norm(order.get(key)) in {"0.0", "cancelado", "cancelada"}
            for key in ("farmalider_forma_pagamento", "pedido_forma_pagamento")
        ):
            return "PAGAMENTO_0_CANCELADO"
        if is_order_cancelled(order):
            return "PEDIDO_CANCELADO"
    if contact is not None:
        fields = get_fields(contact)
        if normalize_farmalider_order_status_code(
            fields.get("pedido_status")
        ) == "3" or norm(fields.get("pedido_status")) in {"3.0", "cancelada"}:
            return "PEDIDO_STATUS_3_CANCELADO_WENI"
        payment = fields.get("pedido_forma_pagamento")
        if normalize_farmalider_payment_code(payment) == "0" or norm(payment) in {
            "0.0",
            "cancelado",
            "cancelada",
        }:
            return "PAGAMENTO_0_CANCELADO_WENI"
    return ""


def member(contact, group_uuid, group_name):
    return any(
        (
            isinstance(g, dict)
            and (g.get("uuid") == group_uuid or g.get("name") == group_name)
        )
        or (isinstance(g, str) and g in {group_uuid, group_name})
        for g in contact.get("groups", []) or []
    )


def field_guard(key, value):
    if key == "pedido_produtos" and text(value):
        try:
            return serialize_weni_order_list(sorted(parse_weni_order_list(text(value))))
        except ValueError:
            return text(value)
    if key in {"pedido_valor", "pedido_forma_pagamento"} and text(value):
        from weni_update import _weni_number_text

        number = _weni_number_text(value)
        if number:
            return number
    if key in {"pedido_data", "compra_recente", "ultima_compra"}:
        dt = business_order_datetime(value)
        if dt is not None:
            return dt.isoformat()
    return text(value)


def guard(contact):
    # Guardas comparam campos físicos da Weni. Os aliases de get_fields(PET)
    # transformariam nossa própria escrita em compra_recente numa alteração
    # externa de ultima_compra e ocultariam mudanças reais nos campos legados.
    fields = contact.get("fields")
    if not isinstance(fields, dict):
        fields = {}
    return {
        "fields": {
            key: field_guard(key, fields.get(key)) for key in sorted(GUARD_FIELDS)
        },
        "name": text(contact.get("name")),
        "urns": sorted(contact.get("urns") or []),
        "groups": sorted(
            text(g.get("uuid") or g.get("name")) if isinstance(g, dict) else text(g)
            for g in contact.get("groups", []) or []
        ),
    }


def digest(value):
    return sha256(
        json.dumps(
            value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        ).encode()
    ).hexdigest()


def atomic_json(path, value):
    path = Path(path)
    from ds_backend.states import save as remote_save

    remote_save(path, value)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, filename = tempfile.mkstemp(prefix="recompra-", suffix=".json", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2)
            handle.flush()
            os.fsync(handle.fileno())
        # Antivirus/indexers can briefly hold the destination open on Windows.
        # Retry only the local atomic replacement of the already flushed file;
        # never replay Weni writes or remove/truncate the previous state.
        for attempt in range(6):
            try:
                os.replace(filename, path)
                break
            except PermissionError:
                if attempt == 5:
                    raise
                logging.warning(
                    "Recompra: arquivo local temporariamente bloqueado; "
                    "nova tentativa de gravação %s/5, sem repetir ações na Weni.",
                    attempt + 1,
                )
                sleep(min(2.0, 0.2 * 2**attempt))
    finally:
        try:
            os.unlink(filename)
        except FileNotFoundError:
            pass
        except OSError:
            # Cleanup must not conceal the actual failure or turn a confirmed
            # replacement into an apparent failure that might prompt a replay.
            logging.warning(
                "Recompra: não foi possível remover um arquivo temporário local. "
                "Preserve o estado e a auditoria."
            )


def load_state(path=STATE, *, purchase_checks_path=None):
    path = Path(path)
    from ds_backend.states import load as remote_load

    remote, data = remote_load(path, {"schema": 1, "contacts": {}}, name="recompra")
    if remote:
        if data.get("schema") != 1 or not isinstance(data.get("contacts"), dict):
            raise RuntimeError(
                "Estado remoto da Recompra inválido; aplicação bloqueada."
            )
    elif not path.exists():
        data = {"schema": 1, "contacts": {}}
    else:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("schema") != 1 or not isinstance(data.get("contacts"), dict):
                raise ValueError()
        except (ValueError, OSError, AttributeError) as exc:
            raise RuntimeError(
                "Estado de recompra inválido. Aplicação bloqueada para evitar duplicidade; preserve o arquivo e investigue."
            ) from exc
    source_path = _purchase_check_path(path, purchase_checks_path)
    if source_path is not None:
        pending = merge_purchase_checks(
            data.get("pending_purchase_checks"),
            load_pending_purchase_checks(source_path),
        )
        if pending or "pending_purchase_checks" in data:
            data["pending_purchase_checks"] = pending
    return data


def _purchase_check_path(state_path, explicit=None):
    if explicit is not None:
        return Path(explicit)
    return (
        WENI_UPDATE_STATE_FILE
        if Path(state_path).resolve() == STATE.resolve()
        else None
    )


def _saved_with_purchase_check(state, uid):
    saved = state["contacts"].get(uid) or {}
    check = (state.get("pending_purchase_checks") or {}).get(uid)
    return {**saved, "pending_purchase_check": check} if check else saved


def _resolve_checked_contact(contact, farm, captured_at, saved):
    try:
        return resolve_latest(contact, farm, captured_at, saved=saved)
    except (FarmaliderLookupError, FarmaliderAuthError, FarmaliderUnavailableError):
        raise
    except FarmaliderError:
        if contact_pending_purchase_check(contact, saved.get("pending_purchase_check")):
            return {"status_confirmacao": "ERRO_API"}, []
        raise


def validate_flow_guards(flow, opt_out_uuid, *, segment="FARMA"):
    profile = profile_for(segment)
    nodes = {node["uuid"]: node for node in flow.get("nodes", [])}
    if not nodes:
        return False
    current = next(iter(nodes.values()))

    def branch(node, category):
        router = node.get("router") or {}
        exit_id = next(
            (
                c.get("exit_uuid")
                for c in router.get("categories", [])
                if c.get("uuid") == category
            ),
            None,
        )
        target = next(
            (
                e.get("destination_uuid")
                for e in node.get("exits", [])
                if e.get("uuid") == exit_id
            ),
            None,
        )
        return nodes.get(target)

    def reject_ends(node):
        seen = set()
        while node:
            if node["uuid"] in seen or node.get("router"):
                return False
            seen.add(node["uuid"])
            if any(
                a.get("type") != "remove_contact_groups"
                for a in node.get("actions", [])
            ):
                return False
            exits = node.get("exits", [])
            if len(exits) != 1:
                return False
            node = nodes.get(exits[0].get("destination_uuid"))
        return True

    expected = [
        ("@contact.groups", "has_group", opt_out_uuid, False),
        (
            "opt_in_marketing" if segment == "PET" else "marketing_opt_in",
            "has_phrase",
            "MKT_RECUSADO",
            False,
        ),
        ("datetime_diff", "has_phrase", f"D{profile.days}_OK", True),
        ("@fields.pedido_produtos", "has_text", None, True),
        ("fields.pedido_status", "has_phrase", "CANCELADO", False),
    ]
    for operand, case_type, argument, accepted in expected:
        if not current or current.get("actions"):
            return False
        router = current.get("router") or {}
        expression = str(router.get("operand") or "")
        if operand not in expression:
            return False
        expected_expression = (
            DAY_EXPRESSION.replace("25", str(profile.days))
            if operand == "datetime_diff"
            else (PET_REFUSAL_EXPRESSION if segment == "PET" else REFUSAL_EXPRESSION)
            if operand in {"marketing_opt_in", "opt_in_marketing"}
            else CANCEL_EXPRESSION
            if operand == "fields.pedido_status"
            else operand
        )
        allowed = {"".join(expected_expression.split())}
        if segment == "PET" and operand == "opt_in_marketing":
            allowed.add("".join(PET_LEGACY_REFUSAL_EXPRESSION.split()))
        if "".join(expression.split()) not in allowed:
            return False
        cases = router.get("cases", [])
        if len(cases) != 1:
            return False
        case = cases[0]
        if case.get("type") != case_type or (
            argument is not None and case.get("arguments") != [argument]
        ):
            return False
        matched = branch(current, case.get("category_uuid"))
        default = branch(current, router.get("default_category_uuid"))
        rejected, current = (default, matched) if accepted else (matched, default)
        if not rejected or not reject_ends(rejected):
            return False
    return bool(
        current
        and len(current.get("actions", [])) == 1
        and any(
            a.get("type") == "send_msg"
            and (a.get("templating", {}).get("template") or {}).get("name")
            == "recompra"
            for a in current.get("actions", [])
        )
    )


def inspect_structure(weni, *, segment="FARMA"):
    profile = profile_for(segment)
    fields = {f.get("key"): f.get("value_type") for f in weni.list_fields()}
    groups = weni.list_groups()
    errors = []

    def find_group(name):
        matches = [g for g in groups if g.get("name") == name]
        if len(matches) != 1 or not matches[0].get("uuid"):
            errors.append(f"Grupo ausente ou ambíguo: {name}")
            return ""
        return matches[0]["uuid"]

    group_uuid, opt_out_uuid = find_group(profile.group), find_group(OPT_OUT)
    for key in sorted(campaign_fields(segment)):
        if key not in fields:
            errors.append(f"Campo obrigatório ausente: {key}")
    if fields.get("pedido_data") != "datetime":
        errors.append("pedido_data precisa ser DateTime.")
    if fields.get("pedido_produtos") != "text":
        errors.append(
            "pedido_produtos precisa ser campo Texto para o conteúdo da campanha."
        )
    if segment == "FARMA" and fields.get("ultimo_pedido") != "text":
        errors.append("ultimo_pedido precisa ser campo Texto para o ID oficial.")
    org = weni.get_org()
    if org.get("name") != f"Delivery {profile.brand}":
        errors.append(
            "O token Weni não corresponde à organização do perfil selecionado."
        )
    if org.get("timezone") != "America/Belem":
        errors.append(
            "Organização Weni precisa usar America/Belem; nenhuma configuração será alterada."
        )
    campaigns = [c for c in weni.list_campaigns() if c.get("name") == profile.group]
    event = {}
    if len(campaigns) != 1:
        errors.append("Campanha ausente ou ambígua.")
    else:
        campaign = campaigns[0]
        if (campaign.get("group") or {}).get("uuid") != group_uuid:
            errors.append("Campanha usa outro grupo.")
        events = weni.list_campaign_events(campaign["uuid"])
        if len(events) != 1:
            errors.append(
                "A campanha deve ter exatamente um evento; múltiplos eventos podem duplicar envio."
            )
        else:
            event = events[0]
            if (
                (event.get("relative_to") or {}).get("key") != "pedido_data"
                or event.get("offset") != profile.days
                or event.get("unit") != "days"
                or (event.get("flow") or {}).get("name") != profile.flow
            ):
                errors.append(
                    f"Evento não corresponde a pedido_data +{profile.days} dias e ao fluxo esperado."
                )
            definition = weni.get_flow_definition(
                (event.get("flow") or {}).get("uuid", "")
            )
            matching = [
                f
                for f in definition.get("flows", [])
                if f.get("uuid") == (event.get("flow") or {}).get("uuid")
            ]
            if len(matching) != 1:
                errors.append("Não foi possível ler o fluxo de recompra.")
            else:
                if not validate_flow_guards(matching[0], opt_out_uuid, segment=segment):
                    errors.append(
                        f"Rotas do fluxo não correspondem às proteções auditadas de D+{profile.days}, cancelamento, recusa, produtos e template; revisar manualmente."
                    )
    return {
        "segment": segment,
        "group_uuid": group_uuid,
        "opt_out_uuid": opt_out_uuid,
        "event_uuid": event.get("uuid", ""),
        "delivery_hour": event.get("delivery_hour", -1),
        "event_signature": digest(event),
        "errors": errors,
    }


def resolve_latest(contact, farm, captured_at, lookup_cache=None, saved=None):
    """Reutiliza seleção de identidade e resolução oficiais, sem novos endpoints."""
    fields = get_fields(contact)
    cadastro_status = cpf_cadastro_status(fields.get("cpf"))
    if cadastro_status:
        return {"status_confirmacao": cadastro_status}, []
    # Esta rotina não deve nem usar ultimo_pedido como localizador implícito.
    safe_contact = {
        **contact,
        "fields": {k: v for k, v in fields.items() if k != "ultimo_pedido"},
    }
    from analytics import normalize_cpf

    cpf = normalize_cpf(fields.get("cpf"))
    if not cpf:
        return None, []
    cache = lookup_cache if lookup_cache is not None else {}
    if cpf not in cache:
        from farmalider_client import FarmaliderBadRequestError

        try:
            cache[cpf] = farm.get_cliente_by_cpf(cpf)
        except FarmaliderBadRequestError:
            cache[cpf] = {"_nexoflow_lookup": "CPF_REJEITADO_API"}
    lookup = (
        cache[cpf].get("_nexoflow_lookup") if isinstance(cache[cpf], dict) else None
    )
    if lookup == "CPF_REJEITADO_API" or lookup in GENERAL_BASE_PENDING:
        return {"status_confirmacao": lookup}, []
    payload = cache[cpf]
    result, selected = select_cliente_response(
        cpf,
        payload,
        weni_identity=weni_customer_identity(contact),
        customer_directory=directory_for(farm),
    )
    if result[0] == "SEM_PEDIDO_API":
        return None, []
    if result[0] not in {"CPF_CONFIRMADO", "CPF_INVALIDO_ENCONTRADO"}:
        return {"status_confirmacao": result[0]}, []
    # Sem ultimoPedido, não reconstruir a compra a partir de campos soltos.
    if not selected or not isinstance(selected.get("ultimoPedido"), dict):
        return None, []
    if not _positive_id(selected["ultimoPedido"].get("id")):
        return {"status_confirmacao": "PEDIDO_ID_INVALIDO_API"}, []
    # The current CPF response determines which order is latest. An older
    # purchase in local state cannot replace it when its items/API GET fail,
    # even if that older purchase can still be fetched and is a valid sale.
    return resolve_contact_order(
        safe_contact,
        farm_client=farm,
        captured_at=captured_at,
        linked_cliente_id=result[1],
        cliente_response=payload,
    )


def pending_group_removal_due(plan, now):
    """Somente remoção revisada, sem campos, com data física conhecida na Weni."""
    date = business_order_datetime(
        (plan.get("guard", {}).get("fields") or {}).get("pedido_data")
    )
    return bool(
        plan.get("reason") == PENDING_GROUP_REMOVAL_REASON
        and plan.get("action") == "remove"
        and plan.get("in_group")
        and not plan.get("fields")
        and not plan.get("purchase")
        and has_incomplete_query(plan)
        and date is not None
        and now.astimezone(TZ) >= date + timedelta(days=7)
    )


def propose(contact, order, items, structure, saved=None, *, now=None):
    now = (now or now_local()).astimezone(TZ)
    profile = profile_for(structure.get("segment", "FARMA"))
    saved = saved or {}
    fields = get_fields(contact)
    in_group = member(contact, structure["group_uuid"], profile.group)
    uid = text(contact.get("uuid"))
    plan = {
        "segment": profile.segment,
        "contact_uuid": uid,
        "guard": guard(contact),
        "fields": {},
        "action": "",
        "reason": "SEM_PEDIDO_CONFIRMADO",
        "order_id": "",
        "purchase": None,
        "in_group": in_group,
        "event_at": "",
        "due_today": False,
        "within_window": False,
        "scheduled_future": False,
        "warnings": [],
        "campaign_products": [],
    }
    diagnostic = text((order or {}).get("status_confirmacao"))
    if contact.get("_distinct_order_refs"):
        plan["_distinct_order_refs"] = contact["_distinct_order_refs"]
    plan["order_resolution_status"] = diagnostic
    if (
        diagnostic == "PEDIDO_SEGMENTO_INVALIDO_API"
        or diagnostic in GENERAL_BASE_PENDING
    ):
        plan["reason"] = diagnostic
    if diagnostic.startswith(("CPF_", "ERRO_", "CLIENTE_")):
        plan["reason"] = diagnostic
    # A recusa e o cancelamento prevalecem até sobre pedidos que a API
    # rotulou como confirmados. Não atualizamos campos desse contato.
    blocked = (
        "RECUSA_MARKETING"
        if (
            refused(contact, segment=profile.segment)
            or member(contact, structure["opt_out_uuid"], OPT_OUT)
        )
        else cancelled_order_reason(order, contact)
    )
    if blocked:
        plan["reason"] = blocked
        if blocked.endswith("_WENI") and order and _sales_order_is_valid(order):
            plan["warnings"].append(
                "STATUS_WENI_DIVERGENTE_API: Weni registra cancelamento, mas a API "
                "retornou venda válida. Bloqueio mantido; revisar na carga Weni."
            )
        if in_group:
            plan["action"] = "remove"
        return plan
    allowed_payments = {"1", "2", "3", "4", "5", "6"}
    official_payment = normalize_farmalider_payment_code(
        (order or {}).get("farmalider_forma_pagamento")
    )
    weni_payment = text(fields.get("pedido_forma_pagamento"))
    if (
        order
        and str(order.get("status_confirmacao", "")).startswith("CONFIRMADO_API")
        and official_payment not in allowed_payments
    ) or (
        weni_payment
        and normalize_farmalider_payment_code(weni_payment) not in allowed_payments
    ):
        plan["reason"] = "PAGAMENTO_INVALIDO"
        if in_group:
            plan["action"] = "remove"
        return plan
    pending_check = contact_pending_purchase_check(
        contact, saved.get("pending_purchase_check")
    )
    if pending_check:
        pending_check = merge_purchase_checks({uid: pending_check})[uid]
        plan["pending_purchase_check"] = pending_check
        plan["purchase_check_resolved"] = official_order_resolves_check(
            pending_check, order
        )
        if not plan["purchase_check_resolved"]:
            plan["reason"] = "PEDIDO_POSTERIOR_PENDENTE_API"
            plan["warnings"].append(
                "Compra posterior identificada; aguardar confirmação oficial."
            )
            if in_group:
                plan["action"] = "remove"
            return plan
    if has_incomplete_query(plan):
        date = business_order_datetime(fields.get("pedido_data"))
        if in_group and date is not None and now >= date + timedelta(days=7):
            plan["reason"] = PENDING_GROUP_REMOVAL_REASON
            plan["action"] = "remove"
            plan["warnings"].append(
                "Pedido sem validação há pelo menos sete dias da data registrada na Weni; "
                "proposta de remoção preventiva do grupo, mantendo cadastro e revalidação."
            )
        elif diagnostic in GENERAL_BASE_PENDING:
            plan["warnings"].append(
                "A base geral FARMA não confirmou o último pedido; nenhuma alteração foi proposta. "
                "O prazo preventivo depende de sete dias completos desde pedido_data."
            )
        return plan
    dt = business_order_datetime((order or {}).get("data_hora"))
    eligible_items = pharmacy_items(items) if profile.segment == "FARMA" else items
    names = [text(item.get("produto_nome")) for item in eligible_items]
    if items and not eligible_items:
        plan["reason"] = "PEDIDO_SOMENTE_PRODUTOS_ANIMAIS"
        plan["order_id"] = text((order or {}).get("pedido_id"))
        if in_group:
            plan["action"] = "remove"
        return plan
    valid = bool(
        order
        and _sales_order_is_valid(order)
        and order.get("status_validacao") == "OK"
        and dt
        and dt <= now
        and items
        and all(text(item.get("produto_nome")) for item in items)
        and names
    )
    if valid and dt is not None:
        order_id = text(order.get("pedido_id"))
        partition = contact.get("_distinct_order_refs")
        if partition and order_id not in partition:
            previous_date = business_order_datetime(fields.get("pedido_data"))
            if previous_date is not None and dt > previous_date:
                plan["reason"] = "PEDIDO_ANTIGO_BLOQUEADO"
                if in_group:
                    plan["action"] = "remove"
                return plan
            return propose(
                contact,
                {"status_confirmacao": "PEDIDO_NAO_CONFIRMADO_BASE_GERAL"},
                [],
                structure,
                saved,
                now=now,
            )
        # Para a cronologia do agendamento, somente pedido_data é consultado.
        # Uma data posterior não pode ser substituída por pedido mais antigo.
        current_order = business_order_datetime(fields.get("pedido_data"))
        saved_dt = business_order_datetime(
            (saved.get("purchase") or {}).get("data_hora")
        )
        if any(other and other > dt for other in (current_order, saved_dt)):
            valid = False
            plan["reason"] = "PEDIDO_ANTIGO_BLOQUEADO"
        else:
            # Usar a validação oficial dos itens, mas não gerar atualizações
            # de campos de Analytics, JSON ou histórico de pedidos na Weni.
            from weni_update import ContactUpdatePlan, _apply_purchase_candidate

            candidate = {
                **contact,
                "fields": {k: v for k, v in fields.items() if k != "ultimo_pedido"},
            }
            if current_order is None:
                candidate["fields"]["pedido_data"] = ""
            purchase_plan = ContactUpdatePlan(uid)
            _apply_purchase_candidate(
                purchase_plan,
                candidate,
                farm_client=None,
                captured_at=now.isoformat(),
                resolved_order=(order, items),
                available_weni_fields=campaign_fields(profile.segment),
            )
            if not purchase_plan.order_validated:
                plan["reason"] = "PEDIDO_INCOMPLETO"
                if in_group:
                    plan["action"] = "remove"
                return plan
            plan["order_id"] = order_id
            plan["campaign_products"] = [
                {
                    "produto_nome": text(item.get("produto_nome")),
                    "produto_codigo": text(item.get("produto_codigo")),
                    "categoria": text(item.get("categoria")),
                }
                for item in eligible_items
            ]
            if len(eligible_items) != len(items):
                plan["warnings"].append(
                    "Pedido misto: produtos animais excluídos da mensagem de recompra."
                )
            plan["purchase"] = {
                "pedido_id": order_id,
                "data_hora": dt.isoformat(),
                "snapshot": serialize_pedido_products(order, items),
            }
            # Referência temporal: pedido_data. A lista de produtos é mantida
            # apenas porque o fluxo existente a exige para exibir a oferta.
            # O JSON completo permanece SOMENTE em state.purchase.snapshot.
            proposal = {
                "pedido_data": dt.isoformat(),
                "pedido_produtos": serialize_weni_order_list(names),
                "pedido_id": order_id,
                "pedido_status": str(
                    normalize_farmalider_order_status_code(
                        order.get("farmalider_status_pedido")
                    )
                ),
                "pedido_forma_pagamento": str(official_payment),
            }
            if profile.segment == "PET":
                proposal["compra_recente"] = dt.isoformat()
            else:
                proposal["ultimo_pedido"] = order_id
            for key, value in proposal.items():
                same = (
                    business_order_datetime(fields.get(key)) == dt
                    if key == "pedido_data"
                    else field_guard(key, fields.get(key)) == field_guard(key, value)
                )
                if not same:
                    plan["fields"][key] = value
            from business_recompra import timing

            plan.update(
                timing(dt, now, profile.days, structure.get("delivery_hour", -1))
            )
            plan["reason"] = (
                f"JANELA_0_A_{profile.days}"
                if plan["within_window"]
                else f"MAIS_DE_{profile.days}_DIAS"
            )
    eligible = valid and plan["within_window"]
    entry = (saved.get("orders") or {}).get(plan["order_id"], {})
    same_reference = not plan["fields"].get("pedido_data")
    if in_group:
        if not eligible or not same_reference:
            plan["action"] = "remove"
        # Troca de referência requer remoção antes de campos e nova admissão
        # com seu próprio ID, somente após validação do resultado remoto.
        if eligible and not same_reference:
            plan["action"] = "replace"
    elif eligible:
        if entry.get("admitted") or entry.get("pending"):
            plan["reason"] = "PEDIDO_JA_ADMITIDO_OU_INDETERMINADO"
        else:
            plan["action"] = "add"
    if plan["action"] == "replace" and (entry.get("admitted") or entry.get("pending")):
        plan["action"] = "remove"
        plan["reason"] = "PEDIDO_JA_ADMITIDO_OU_INDETERMINADO"
    _refresh_plan_deadline(plan, now)
    return plan


def _refresh_plan_deadline(plan, now):
    event_at = business_order_datetime(plan.get("event_at"))
    plan["scheduled_future"] = bool(event_at and event_at > now.astimezone(TZ))
    if plan["action"] in {"add", "replace"} and not plan["scheduled_future"]:
        plan["action"] = "remove" if plan["in_group"] else ""
        days = profile_for(plan.get("segment", "FARMA")).days
        plan["reason"] = f"HORARIO_D{days}_ENCERRADO"
        plan["warnings"].append(
            f"Horário do evento D+{days} encerrado; nenhuma nova inclusão será realizada."
        )


def finalize_review(review, now):
    """Refresh deadlines after a long scan, before presenting the frozen review."""
    ensure_review_current(review, now)
    for plan in review["plans"]:
        _refresh_plan_deadline(plan, now)
        audit_plan(plan)
    review["generated_at"] = now.isoformat()
    return review


def campaign_field_errors(plan, contact):
    profile = profile_for(plan.get("segment", "FARMA"))
    actual = get_fields(contact)
    expected = {**plan["guard"]["fields"], **plan["fields"]}
    errors = {
        key
        for key in campaign_fields(profile.segment)
        if not text(actual.get(key))
        or field_guard(key, actual.get(key)) != field_guard(key, expected.get(key))
    }
    if normalize_farmalider_order_status_code(actual.get("pedido_status")) not in {
        "-2",
        "-1",
        "0",
        "4",
        "1",
        "2",
    }:
        errors.add("pedido_status")
    if normalize_farmalider_payment_code(actual.get("pedido_forma_pagamento")) not in {
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
    }:
        errors.add("pedido_forma_pagamento")
    if text(actual.get("pedido_id")) != text(plan.get("order_id")):
        errors.add("pedido_id")
    purchase = business_order_datetime((plan.get("purchase") or {}).get("data_hora"))
    date_fields = (
        ("pedido_data", "compra_recente")
        if profile.segment == "PET"
        else ("pedido_data",)
    )
    for key in date_fields:
        if purchase is None or business_order_datetime(actual.get(key)) != purchase:
            errors.add(key)
    if profile.segment == "FARMA" and text(actual.get("ultimo_pedido")) != text(
        plan.get("order_id")
    ):
        errors.add("ultimo_pedido")
    return sorted(errors)


def audit_plan(plan):
    profile = profile_for(plan.get("segment", "FARMA"))
    if not plan.get("contact_uuid"):
        raise RuntimeError("Plano sem UUID.")
    if not set(plan["fields"]).issubset(campaign_fields(profile.segment)):
        raise RuntimeError("Plano tenta alterar campo fora da recompra.")
    if plan["action"] not in {"", "add", "remove", "replace"}:
        raise RuntimeError("Ação de grupo inválida.")
    if plan.get("reason") == PENDING_GROUP_REMOVAL_REASON:
        date = business_order_datetime(
            (plan.get("guard", {}).get("fields") or {}).get("pedido_data")
        )
        if (
            plan["action"] != "remove"
            or not plan.get("in_group")
            or plan["fields"]
            or plan.get("purchase")
            or date is None
            or not has_incomplete_query(plan)
        ):
            raise RuntimeError(
                "Remoção por pendência sem evidência de prazo e consulta incompleta."
            )
    if plan["action"] in {"add", "replace"} and (
        not plan["within_window"]
        or not plan.get("scheduled_future")
        or plan["reason"] != f"JANELA_0_A_{profile.days}"
        or not plan["purchase"]
    ):
        raise RuntimeError(
            f"Inclusão sem pedido validado na janela de 0 a {profile.days} dias."
        )
    if plan["reason"] == f"JANELA_0_A_{profile.days}" or plan["action"] in {
        "add",
        "replace",
    }:
        missing = campaign_field_errors(
            plan, {"fields": {**plan["guard"]["fields"], **plan["fields"]}}
        )
        if missing:
            raise RuntimeError(
                "Campos essenciais da campanha incompletos ou divergentes: "
                + ",".join(missing)
            )
        products = plan.get("campaign_products")
        if (
            not isinstance(products, list)
            or not products
            or any(
                not isinstance(item, dict)
                or not text(item.get("produto_nome"))
                or (profile.segment == "FARMA" and is_animal_product(item))
                for item in products
            )
        ):
            raise RuntimeError(
                "Produtos da recompra não foram validados para a campanha humana. Gere um novo dry-run."
            )
        expected = serialize_weni_order_list(
            [text(item["produto_nome"]) for item in products]
        )
        effective = plan["fields"].get(
            "pedido_produtos", plan["guard"]["fields"].get("pedido_produtos")
        )
        if field_guard("pedido_produtos", effective) != field_guard(
            "pedido_produtos", expected
        ):
            raise RuntimeError(
                "Lista de produtos da campanha diverge da revisão de produtos humanos."
            )


def make_review(plans, structure, *, now=None, state=None):
    now = now or now_local()
    _validate_review_uuids(plans)
    for plan in plans:
        if plan.get("segment", "FARMA") != structure.get("segment", "FARMA"):
            raise RuntimeError("Plano de outro perfil; aplicação bloqueada.")
        audit_plan(plan)
    review = {
        "schema": 1,
        "day": now.astimezone(TZ).date().isoformat(),
        "created_at": now.isoformat(),
        "policy": profile_for(structure.get("segment", "FARMA")).policy,
        "structure": structure,
        "state_sha256": digest(state or {"schema": 1, "contacts": {}}),
        "plans": plans,
    }

    reservas = reservas_farma.carregar(structure.get("segment", "FARMA"))
    reservas.registrar(review)
    if reservas.sha256:
        review["contatos_reservados"] = sorted(reservas.contatos)
    return review


def write_review(review, path=REVIEW):
    path = Path(path)
    atomic_json(path, {"review": review, "sha256": digest(review)})
    profile = profile_for(review["structure"].get("segment", "FARMA"))
    counts = Counter(plan["reason"] for plan in review["plans"])
    lines = [
        f"NexoFlow {CURRENT_VERSION} — Revisão {profile.brand} D+{profile.days}",
        f"Dia local: {date.fromisoformat(review['day']).strftime('%d/%m/%y')}",
        f"Dados capturados em: {business_datetime_text(review['created_at'])}",
        f"Horários conferidos ao concluir: {business_datetime_text(review.get('generated_at', review['created_at']))}",
        f"Política: grupo entre 0 e {profile.days} dias; envio somente D+{profile.days}. Cancelamentos e recusas bloqueados. Perfil {profile.segment}; consentimento preservado.",
        "Sem disparos, sem alterações de campanha. Horário já passado não cria envio retroativo.",
        "Pendências: " + "; ".join(review["structure"]["errors"]),
        f"Resultados: {dict(counts)}",
    ]
    if "contatos_reservados" in review:
        lines.append(f"Reservas do operador: {len(review['contatos_reservados'])} contatos protegidos. As propostas desses contatos serão adiadas.")
    deferred = (review.get("selection") or {}).get("adiados_base_geral", 0)
    if deferred:
        lines.append(
            f"Base geral indisponível. {deferred} contatos adiados até a próxima revisão."
        )
    lines.extend(public_review_lines(review))
    if review.get("pagination"):
        lines.append(f"Paginação consolidada: {review['pagination']}")
    cadastro = [
        {
            "contact_uuid": plan["contact_uuid"],
            "motivo": plan.get("order_resolution_status") or plan["reason"],
            "cpf_original": plan["guard"]["fields"].get("cpf", ""),
        }
        for plan in review["plans"]
        if (plan.get("order_resolution_status") or plan["reason"])
        in {"CPF_INVALIDO_CADASTRO", "CPF_NAO_INFORMADO"}
    ]
    private = path.parent / "privado"
    private.mkdir(parents=True, exist_ok=True, mode=0o700)
    cadastro_path = private / f"{path.stem}_cadastro_pendente.json"
    atomic_json(cadastro_path, {"review_sha256": digest(review), "contatos": cadastro})
    lines.append(
        f"Cadastros a corrigir: {len(cadastro)}; detalhes privados em {cadastro_path.name} na pasta privado."
    )
    lines.append(
        "Detalhes abaixo: alterações e avisos. O JSON privado contém a revisão completa; não compartilhe os arquivos com dados de clientes."
    )
    for plan in review["plans"]:
        if not (plan["action"] or plan["fields"] or plan.get("warnings")):
            continue
        lines.append(
            f"Contato {plan['contact_uuid']} | pedido {plan['order_id']} | {plan['reason']} | grupo={plan['action'] or 'sem mudança'} | evento={plan['event_at']} | horário futuro={plan['scheduled_future']} | avisos={plan.get('warnings', [])}"
        )
        lines.extend(
            f"  {key}: {text(plan['guard']['fields'].get(key))} -> {value}"
            for key, value in plan["fields"].items()
        )
    path.with_suffix(".txt").write_text("\n".join(lines) + "\n", encoding="utf-8-sig")


def read_review(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    review = data.get("review")
    if (
        not isinstance(review, dict)
        or data.get("sha256") != digest(review)
        or review.get("schema") != 1
        or review.get("policy")
        != profile_for(review.get("structure", {}).get("segment", "FARMA")).policy
    ):
        raise RuntimeError("Revisão inválida ou alterada. Nenhuma aplicação iniciada.")
    reservas_farma.carregar(review["structure"].get("segment", "FARMA")).conferir_revisao(review)
    _validate_review_uuids(review["plans"])
    for plan in review["plans"]:
        if plan.get("segment", "FARMA") != review["structure"].get("segment", "FARMA"):
            raise RuntimeError("Plano de outro perfil; aplicação bloqueada.")
        audit_plan(plan)
    return review


def _validate_review_uuids(plans):
    seen = set()
    for plan in plans:
        uid = plan.get("contact_uuid")
        if not uid or uid in seen:
            raise RuntimeError(
                "Revisão contém UUID ausente ou duplicado. Gere uma nova revisão consolidada."
            )
        seen.add(uid)


def append_audit(event, path=AUDIT):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def safe_error_frames(exc):
    """Somente arquivo, linha e função, sem payloads, URLs, tokens ou dados pessoais."""
    return [
        f"{Path(frame.filename).name}:{frame.lineno}:{frame.name}"
        for frame in traceback.extract_tb(exc.__traceback__)[-8:]
    ]


def diagnose_state(state_path=STATE, audit_path=AUDIT):
    """Conciliação preliminar somente leitura, sem GET/POST nas APIs."""
    state = load_state(state_path)
    contacts = state["contacts"]
    counts = Counter()
    pending_uuids = []
    for uid, contact in contacts.items():
        if not isinstance(contact, dict) or not isinstance(
            contact.get("orders", {}), dict
        ):
            raise RuntimeError(
                "Estado de recompra malformado; não altere nem reinicie a carga."
            )
        for order in contact.get("orders", {}).values():
            if not isinstance(order, dict):
                raise RuntimeError(
                    "Registro de pedido malformado no estado de recompra."
                )
            if order.get("admitted"):
                counts["admissoes_confirmadas_localmente"] += 1
            if order.get("pending"):
                counts["inclusoes_pendentes_ou_indeterminadas"] += 1
                if len(pending_uuids) < 20:
                    pending_uuids.append(uid)
    audit_counts = Counter()
    last_failures = []
    audit_file = Path(audit_path)
    if audit_file.exists():
        with audit_file.open(encoding="utf-8") as handle:
            for number, line in enumerate(handle, 1):
                if not line.strip():
                    continue
                try:
                    event = json.loads(line)
                except (ValueError, TypeError) as exc:
                    raise RuntimeError(
                        f"Auditoria malformada na linha {number}; preserve o arquivo para investigação."
                    ) from exc
                if not isinstance(event, dict):
                    raise RuntimeError(
                        f"Auditoria malformada na linha {number}; preserve o arquivo."
                    )
                status = event.get("status") or "SEM_STATUS"
                audit_counts[status] += 1
                if status in {
                    "FALHA_OU_RESULTADO_INDETERMINADO",
                    "CONFLITO_PRE_INCLUSAO",
                    "CAMPOS_PENDENTES_APOS_INCLUSAO",
                    "REVISAO_EXPIRADA_DURANTE_APLICACAO",
                }:
                    last_failures.append(
                        {
                            key: event.get(key)
                            for key in (
                                "contact_uuid",
                                "pedido_id",
                                "status",
                                "stage",
                                "error_type",
                                "reason",
                                "at",
                            )
                            if event.get(key)
                        }
                    )
                    last_failures = last_failures[-10:]
    return {
        "somente_leitura": True,
        "contatos_com_estado": len(contacts),
        **dict(counts),
        "uuids_pendentes_amostra_20": pending_uuids,
        "eventos_auditoria": dict(audit_counts),
        "ultimas_pendencias_auditoria": last_failures,
        "aviso": "Pending não comprova envio. Reconciliar Weni e auditoria antes de qualquer novo apply.",
    }


def _validate_apply_review(review, weni, state_path, audit_path, now_fn, read_structure):
    profile = profile_for(review.get("structure", {}).get("segment", "FARMA"))
    if profile.segment == "PET" and (
        Path(state_path) == Path("logs/recompra_state.json")
        or Path(audit_path) == Path("logs/recompra_audit.jsonl")
    ):
        raise RuntimeError("O perfil PET exige estado e auditoria separados.")
    if review.get("policy") != profile.policy:
        raise RuntimeError(
            "Revisão anterior à política atual. Gere um novo dry-run e revise antes de aplicar."
        )
    reservas = reservas_farma.carregar(profile.segment)
    reservas.conferir_revisao(review)
    _validate_review_uuids(review["plans"])
    now = now_fn()
    ensure_review_current(review, now)
    structure = (
        read_structure(weni)
        if profile.segment == "FARMA"
        else read_structure(weni, segment=profile.segment)
    )
    ensure_review_current(review, now_fn())
    if structure["errors"]:
        raise RuntimeError("Aplicação bloqueada: " + "; ".join(structure["errors"]))
    if structure != review["structure"]:
        raise RuntimeError("Campanha ou campos mudaram depois da revisão.")
    return profile, reservas, structure, now


def _finish_selection(review, state, profile, summary):
    """Só confirma a posição Weni depois de uma seleção completa."""
    selection = review.get("selection") or {}
    deferred = selection.get("adiados_base_geral", 0)
    if deferred:
        # Uma indisponibilidade de lote, com saldo explícito de contatos.
        # Não mover o cursor Weni nem podar o índice em uma carga parcial.
        summary["falhas_base_geral"] += 1
        summary["consultas_pendentes"] += deferred
    elif selection.get("complete"):
        index_state = state.setdefault("incremental", {})
        state["segment"] = profile.segment
        if selection.get("full_refresh"):
            live_ids = set(selection["contact_uuids"])
            index_state["contacts"] = {
                uid: data
                for uid, data in index_state.get("contacts", {}).items()
                if uid in live_ids
            }
        index_state.update({"ready": True, "cursor": selection["cursor"]})
        return True
    return False


def apply_review(
    review,
    weni,
    farm,
    *,
    state_path=STATE,
    now_fn=now_local,
    audit_path=AUDIT,
    purchase_checks_path=None,
    pending_report_path=None,
    read_structure=None,
    resolve_checked_contact=None,
):
    """Somente snapshots revisados; conflito ou confirmação incerta bloqueia inclusão."""
    read_structure = read_structure or inspect_structure
    resolve_checked_contact = resolve_checked_contact or _resolve_checked_contact
    profile, reservas, structure, now = _validate_apply_review(
        review, weni, state_path, audit_path, now_fn, read_structure
    )
    summary = Counter()
    write_metrics = RecompraWriteMetrics()
    started = monotonic()
    writes_started = False
    execution_id = uuid4().hex
    pending_events = []

    def record_event(event):
        event = {**event, "execution_id": execution_id}
        event.setdefault("at", now_fn().isoformat())
        append_audit(event, audit_path)
        if event["status"] not in {"APLICADO", "ESTADO_LOCAL_ATUALIZADO"}:
            pending_events.append(event)

    def check_day():
        ensure_review_current(review, now_fn(), allow_refresh=not writes_started)

    def defer_query(uid, stage, *, error=None, plan=None, group_removed=False):
        summary["consultas_pendentes"] += 1
        record_event(
            {
                "contact_uuid": uid,
                "status": "CONSULTA_PENDENTE",
                "stage": stage,
                **({"group_removal_confirmed": True} if group_removed else {}),
                "error_type": type(error).__name__
                if error is not None
                else "CONSULTA_INCOMPLETA",
                "motivos_consulta": incomplete_query_summary([plan])["motivos_consulta"]
                if plan is not None
                else {error.code: 1}
                if isinstance(error, FarmaliderLookupError)
                else {},
                "at": now_fn().isoformat(),
            },
        )

    with state_lock(state_path):
        state = (
            load_state(state_path, purchase_checks_path=purchase_checks_path)
            if purchase_checks_path is not None
            else load_state(state_path)
        )
        check_path = _purchase_check_path(state_path, purchase_checks_path)
        check_day()
        if digest(state) != review["state_sha256"]:
            raise RuntimeError("Estado mudou após a revisão. Gere um novo dry-run.")
        from farmalider_client import FarmaliderClient

        if isinstance(farm, FarmaliderClient):
            farm.reset_execution_reads()
        reads = RecompraReadCache(farm)
        from recompra_incremental import remember_plan

        state_dirty = False
        for index, reviewed in enumerate(review["plans"], 1):
            check_day()
            if index > 1 and (index - 1) % PROGRESS_LOG_EVERY_CONTACTS == 0:
                logging.info(
                    "Recompra aplicação: contatos=%s/%s; resultados=%s; cache=%s; HTTP=%s.",
                    index - 1,
                    len(review["plans"]),
                    dict(summary),
                    reads.metrics(),
                    http_requests(farm),
                )
            if reviewed.get("segment", "FARMA") != profile.segment:
                raise RuntimeError("Plano de outro perfil; aplicação bloqueada.")
            audit_plan(reviewed)
            uid = reviewed["contact_uuid"]
            state_dirty |= remember_plan(
                state, reviewed, structure, now_fn(), confirmed=False, retry=True
            )
            if reservas.protege(uid):
                summary["reservados"] += 1
                record_event({"contact_uuid": uid, "status": "RESERVADO", "acao_adiada": reviewed["action"]})
                continue
            if has_incomplete_query(reviewed) and not pending_group_removal_due(
                reviewed, now_fn()
            ):
                defer_query(uid, "consulta_da_revisao", plan=reviewed)
                continue
            saved = _saved_with_purchase_check(state, uid)
            # Um plano sem trabalho não autoriza novas alterações descobertas
            # depois da revisão; elas serão propostas no próximo dry-run.
            if not plan_needs_apply(reviewed, saved):
                summary["sem_mudanca"] += 1
                state_dirty |= remember_plan(state, reviewed, structure, now_fn())
                continue
            if _local_purchase_only(reviewed):
                # A revisão já comprovou a compra. Persistir somente esse
                # snapshot não escreve/admite ninguém na Weni e não precisa
                # de GET remoto. Checkpoint único para este trabalho local;
                # interrupção antes dele somente repete cálculo, nunca POST.
                local = state["contacts"].setdefault(uid, {"orders": {}})
                local["purchase"] = deepcopy(reviewed["purchase"])
                state_dirty = True
                remember_plan(state, reviewed, structure, now_fn())
                summary["estado_local"] += 1
                record_event({"contact_uuid": uid, "status": "ESTADO_LOCAL_ATUALIZADO"})
                continue
            try:
                current = weni.get_contact(uuid=uid)
            except (WeniError, RequestException) as exc:
                check_day()
                defer_query(uid, "reler_contato", error=exc)
                continue
            check_day()
            if not current or guard(current) != reviewed["guard"]:
                summary["conflitos"] += 1
                actual_guard = guard(current) if current else {}
                expected_guard = reviewed["guard"]
                record_event(
                    {
                        "contact_uuid": uid,
                        "status": "CONFLITO_CONTATO",
                        "contact_missing": not bool(current),
                        "changed_fields": sorted(
                            key
                            for key in expected_guard["fields"]
                            if expected_guard["fields"].get(key)
                            != actual_guard.get("fields", {}).get(key)
                        ),
                        "changed_sections": [
                            key
                            for key in ("name", "urns", "groups")
                            if actual_guard.get(key) != expected_guard.get(key)
                        ],
                    }
                )
                continue
            if local_blocking_reason(current, structure):
                order, items = None, []
            else:
                try:
                    order, items = resolve_checked_contact(
                        current, reads, now_fn().isoformat(), saved
                    )
                except (FarmaliderAuthError, FarmaliderUnavailableError):
                    raise
                except (FarmaliderError, RequestException) as exc:
                    check_day()
                    if pending_group_removal_due(reviewed, now_fn()):
                        code = (
                            exc.code
                            if isinstance(exc, FarmaliderLookupError)
                            else "ERRO_API"
                        )
                        order, items = {"status_confirmacao": code}, []
                    else:
                        defer_query(uid, "reconsultar_pedido", error=exc)
                        continue
            check_day()
            if reviewed.get("_distinct_order_refs"):
                current["_distinct_order_refs"] = reviewed["_distinct_order_refs"]
            fresh = propose(current, order, items, structure, saved, now=now_fn())
            check_day()
            if has_incomplete_query(fresh) and not pending_group_removal_due(
                fresh, now_fn()
            ):
                defer_query(uid, "reconsultar_pedido", plan=fresh)
                continue
            if any(
                fresh[key] != reviewed[key]
                for key in (
                    "fields",
                    "action",
                    "order_id",
                    "reason",
                    "purchase",
                    "event_at",
                    "due_today",
                    "within_window",
                    "scheduled_future",
                )
            ) or any(
                fresh.get(key) != reviewed.get(key)
                for key in (
                    "warnings",
                    "pending_purchase_check",
                    "purchase_check_resolved",
                    "campaign_products",
                )
            ):
                summary["conflitos"] += 1
                record_event(
                    {
                        "contact_uuid": uid,
                        "status": "CONFLITO_PEDIDO_OU_DIA",
                        "changed_sections": sorted(
                            key
                            for key in (
                                "fields",
                                "action",
                                "order_id",
                                "reason",
                                "purchase",
                                "event_at",
                                "due_today",
                                "within_window",
                                "scheduled_future",
                                "warnings",
                                "pending_purchase_check",
                                "purchase_check_resolved",
                                "campaign_products",
                            )
                            if fresh.get(key) != reviewed.get(key)
                        ),
                        "changed_fields": sorted(
                            key
                            for key in set(fresh["fields"]) | set(reviewed["fields"])
                            if fresh["fields"].get(key) != reviewed["fields"].get(key)
                        ),
                    }
                )
                continue
            # A passagem do relógio não pode antecipar uma remoção para antes do prazo.
            if fresh.get(
                "reason"
            ) == PENDING_GROUP_REMOVAL_REASON and not pending_group_removal_due(
                fresh, now_fn()
            ):
                defer_query(uid, "prazo_de_remocao_nao_confirmado", plan=fresh)
                continue
            action = fresh["action"]
            if not plan_needs_apply(fresh, saved):
                summary["sem_mudanca"] += 1
                continue
            # Persistir intenção antes de qualquer inclusão: uma resposta perdida
            # não autoriza reentrar no grupo na próxima execução.
            previous_state = deepcopy(state["contacts"].get(uid, {}))
            contact_state = state["contacts"].setdefault(uid, {"orders": {}})
            contact_state.setdefault("orders", {})
            if fresh["purchase"]:
                contact_state["purchase"] = fresh["purchase"]
            entry = (
                contact_state["orders"].setdefault(fresh["order_id"], {})
                if fresh["order_id"]
                else {}
            )
            if action in {"add", "replace"}:
                entry.update(
                    {
                        "pending": True,
                        "day": review["day"],
                        "event_uuid": structure["event_uuid"],
                    }
                )
            if contact_state != previous_state:
                check_day()
                if action in {"add", "replace"}:
                    writes_started = True
                    atomic_json(state_path, state)
                else:
                    state_dirty = True
            persisted_state = deepcopy(contact_state)
            stage = "preparacao"
            try:
                if fresh.get("reason") == PENDING_GROUP_REMOVAL_REASON:
                    stage = "reler_antes_remocao_por_pendencia"
                    try:
                        latest = weni.get_contact(uuid=uid)
                    except (WeniError, RequestException) as exc:
                        defer_query(uid, stage, error=exc)
                        continue
                    check_day()
                    if (
                        not latest
                        or guard(latest) != fresh["guard"]
                        or not pending_group_removal_due(fresh, now_fn())
                    ):
                        raise PreAdmissionConflict(
                            "Contato ou prazo mudou antes da remoção por pendência."
                        )
                if action in {"remove", "replace"}:
                    stage = "remover_grupo"
                    check_day()
                    writes_started = True
                    weni.contact_group_action(
                        uid, action="remove", group=structure["group_uuid"]
                    )
                    stage = "confirmar_remocao"
                    removed_contact = weni.get_contact(uuid=uid)
                    if not removed_contact or member(
                        removed_contact, structure["group_uuid"], profile.group
                    ):
                        raise RuntimeError(
                            "Remoção do agendamento anterior não foi confirmada."
                        )
                    write_metrics.confirm_removal(uid)
                if fresh["fields"]:
                    stage = "atualizar_campos"
                    check_day()
                    writes_started = True
                    response = weni.update_contact_fields(uid, fresh["fields"])
                    write_metrics.observe_fields(uid, fresh["fields"], response)
                    if action not in {"add", "replace"}:
                        stage = "confirmar_campos"
                        _confirm_written_fields(
                            weni,
                            uid,
                            fresh["fields"],
                            response,
                            write_metrics=write_metrics,
                        )
                if action in {"add", "replace"}:
                    stage = "reler_antes_inclusao"
                    if check_path is not None:
                        latest_check = load_pending_purchase_checks(check_path).get(uid)
                        initial_check = (
                            state.get("pending_purchase_checks") or {}
                        ).get(uid)
                        if latest_check and latest_check != initial_check:
                            raise PreAdmissionConflict(
                                "Evidência de compra posterior mudou após a revisão."
                            )
                    # Releitura imediatamente antes de admitir: recusa concorrente
                    # e mudanças externas não podem ser ignoradas.
                    latest = weni.get_contact(uuid=uid)
                    write_metrics.observe_fields(uid, fresh["fields"], latest)
                    if not latest:
                        raise PreAdmissionConflict("Contato ausente antes da inclusão.")
                    expected = dict(fresh["guard"])
                    expected["fields"] = {
                        **expected["fields"],
                        **{k: field_guard(k, v) for k, v in fresh["fields"].items()},
                    }
                    actual = guard(latest)
                    actual["groups"] = [
                        g
                        for g in actual["groups"]
                        if g not in {structure["group_uuid"], profile.group}
                    ]
                    expected["groups"] = [
                        g
                        for g in expected["groups"]
                        if g not in {structure["group_uuid"], profile.group}
                    ]
                    purchase_dt = business_order_datetime(
                        fresh["purchase"]["data_hora"]
                    )
                    if purchase_dt is None:
                        raise RuntimeError(
                            "Data da compra inválida; inclusão no grupo interrompida."
                        )
                    if (
                        actual != expected
                        or refused(latest, segment=profile.segment)
                        or member(latest, structure["opt_out_uuid"], OPT_OUT)
                        or cancelled_order_reason(order, latest)
                    ):
                        # Diagnóstico por NOMES de campos: nunca expor conteúdo, CPF, URNs ou token.
                        field_diffs = sorted(
                            k
                            for k in expected["fields"]
                            if actual["fields"].get(k) != expected["fields"].get(k)
                        )
                        other_diffs = [
                            k
                            for k in ("name", "urns", "groups")
                            if actual[k] != expected[k]
                        ]
                        if refused(latest, segment=profile.segment) or member(
                            latest, structure["opt_out_uuid"], OPT_OUT
                        ):
                            other_diffs.append("opt_out_marketing")
                        if cancelled_order_reason(order, latest):
                            other_diffs.append("pedido_ou_pagamento_cancelado")
                        raise PreAdmissionConflict(
                            "Guarda divergiu antes da inclusão: campos="
                            + ",".join(field_diffs)
                            + "; demais="
                            + ",".join(other_diffs)
                        )
                    if (
                        not 0
                        <= (now_fn().astimezone(TZ).date() - purchase_dt.date()).days
                        <= profile.days
                    ):
                        check_day()
                        raise RuntimeError(
                            f"Janela de 0 a {profile.days} dias terminou durante a aplicação."
                        )
                    event_at = business_order_datetime(fresh["event_at"])
                    if event_at is None or event_at <= now_fn().astimezone(TZ):
                        raise PreAdmissionConflict(
                            f"HORARIO_D{profile.days}_ENCERRADO: horário do evento passou antes da inclusão."
                        )
                    check_day()
                    writes_started = True
                    stage = "adicionar_grupo"
                    weni.contact_group_action(
                        uid, action="add", group=structure["group_uuid"]
                    )
                    # Resposta HTTP/POST não comprova adesão. Somente a
                    # releitura da Weni confirma a inclusão; nunca repetir POST.
                    stage = "confirmar_inclusao_no_grupo"
                    verified = None
                    for attempt in range(3):
                        # Depois do POST, ainda que passe da meia-noite,
                        # confirmar o resultado conhecido via GET e persistir.
                        # Não há nenhum novo POST de inclusão nesta etapa.
                        verified = weni.get_contact(uuid=uid)
                        if verified and member(
                            verified, structure["group_uuid"], profile.group
                        ):
                            break
                        if attempt < 2:
                            sleep(0.3)
                    if not verified or not member(
                        verified, structure["group_uuid"], profile.group
                    ):
                        raise RuntimeError(
                            "POST de inclusão sem confirmação de associação na Weni."
                        )
                    write_metrics.confirm_remote(uid)
                    write_metrics.observe_fields(uid, fresh["fields"], verified)
                    if (
                        refused(verified, segment=profile.segment)
                        or member(verified, structure["opt_out_uuid"], OPT_OUT)
                        or cancelled_order_reason(order, verified)
                        or campaign_field_errors(fresh, verified)
                    ):
                        # A campanha pode ter sido alterada por outra automação após a admissão.
                        # Remover o grupo evita deixar uma referência incompleta agendada.
                        changed = campaign_field_errors(fresh, verified)
                        stage = "remover_inclusao_sem_campos_confirmados"
                        weni.contact_group_action(
                            uid, action="remove", group=structure["group_uuid"]
                        )
                        stage = "confirmar_remocao_sem_campos"
                        after_removal = weni.get_contact(uuid=uid)
                        if not after_removal or member(
                            after_removal, structure["group_uuid"], profile.group
                        ):
                            raise RuntimeError(
                                "A remoção preventiva não foi confirmada; preserve o estado para conciliação."
                            )
                        write_metrics.confirm_removal(uid, preventive=True)
                        raise CampaignFieldsPending(changed)
                    write_metrics.confirm_admission(uid)
                    entry.update(
                        {
                            "pending": False,
                            "admitted": True,
                            "admitted_at": now_fn().isoformat(),
                        }
                    )
                if fresh["in_group"] and fresh["order_id"] and action == "":
                    entry.update({"admitted": True, "pending": False})
                if fresh.get("purchase_check_resolved"):
                    resolved = {uid: fresh["pending_purchase_check"]}
                    if check_path is not None:
                        register_pending_purchase_checks(
                            {}, path=check_path, resolved=resolved
                        )
                    state.get("pending_purchase_checks", {}).pop(uid, None)
                    writes_started = True
                    atomic_json(state_path, state)
                if contact_state != persisted_state:
                    stage = "persistir_confirmacao"
                    if action in {"add", "replace"}:
                        writes_started = True
                        atomic_json(state_path, state)
                    else:
                        state_dirty = True
                summary["aplicados"] += 1
                write_metrics.complete_plan(uid)
                # O plano fresco mantém as provas incrementais da revisão.
                fresh["_incremental"] = reviewed.get("_incremental")
                state_dirty |= remember_plan(state, fresh, structure, now_fn())
                stage = "registrar_auditoria"
                record_event(
                    {
                        "contact_uuid": uid,
                        "pedido_id": fresh["order_id"],
                        "status": "APLICADO",
                        "action": action,
                        "reason": fresh["reason"],
                        "group_confirmed": action in {"add", "replace"},
                        **(
                            {
                                "group_removal_confirmed": True,
                                "revalidation_pending": True,
                                "order_date": fresh["guard"]["fields"].get(
                                    "pedido_data", ""
                                ),
                                "query_status": fresh.get(
                                    "order_resolution_status", ""
                                ),
                            }
                            if fresh.get("reason") == PENDING_GROUP_REMOVAL_REASON
                            else {}
                        ),
                        "at": now_fn().isoformat(),
                    },
                )
                if fresh.get("reason") == PENDING_GROUP_REMOVAL_REASON:
                    defer_query(
                        uid,
                        "aguardando_revalidacao_apos_remocao",
                        plan=fresh,
                        group_removed=True,
                    )
            except CampaignFieldsPending as exc:
                summary["conflitos"] += 1
                record_event(
                    {
                        "contact_uuid": uid,
                        "pedido_id": fresh["order_id"],
                        "status": "CAMPOS_PENDENTES_APOS_INCLUSAO",
                        "stage": stage,
                        "changed_fields": exc.fields,
                        "group_removal_confirmed": True,
                    }
                )
                # A campanha pode ter observado o primeiro POST. Preservar pending
                # impede uma segunda admissão automática do mesmo pedido.
                continue
            except PreAdmissionConflict as exc:
                # O POST de admissão NÃO foi tentado. O pending criado nesta
                # passagem não pode impedir uma nova revisão do mesmo pedido.
                if action in {"add", "replace"}:
                    entry["pending"] = False
                    atomic_json(state_path, state)
                summary["conflitos"] += 1
                logging.warning(
                    "Recompra: conflito antes da %s; etapa=%s; contato=%s; motivo=%s.",
                    "remoção"
                    if fresh.get("reason") == PENDING_GROUP_REMOVAL_REASON
                    else "inclusão",
                    stage,
                    uid,
                    str(exc),
                )
                record_event(
                    {
                        "contact_uuid": uid,
                        "pedido_id": fresh["order_id"],
                        "status": "CONFLITO_PRE_REMOCAO"
                        if fresh.get("reason") == PENDING_GROUP_REMOVAL_REASON
                        else "CONFLITO_PRE_INCLUSAO",
                        "stage": stage,
                        "reason": str(exc),
                        "at": now_fn().isoformat(),
                    },
                )
                continue
            except ReviewExpiredError:
                if contact_state != persisted_state:
                    atomic_json(state_path, state)
                record_event(
                    {
                        "contact_uuid": uid,
                        "pedido_id": fresh["order_id"],
                        "status": "REVISAO_EXPIRADA_DURANTE_APLICACAO",
                        "at": now_fn().isoformat(),
                    },
                )
                raise
            except Exception as exc:
                frames = safe_error_frames(exc)
                logging.error(
                    "Recompra falhou: contato=%s; pedido=%s; etapa=%s; tipo=%s; "
                    "errno=%s; winerror=%s; origem=%s.",
                    uid,
                    fresh["order_id"],
                    stage,
                    type(exc).__name__,
                    getattr(exc, "errno", None),
                    getattr(exc, "winerror", None),
                    " > ".join(frames),
                )
                if contact_state != persisted_state:
                    atomic_json(state_path, state)
                record_event(
                    {
                        "contact_uuid": uid,
                        "pedido_id": fresh["order_id"],
                        "status": "FALHA_OU_RESULTADO_INDETERMINADO",
                        "stage": stage,
                        "error_type": type(exc).__name__,
                        "origin": frames,
                        "at": now_fn().isoformat(),
                    },
                )
                raise RuntimeError(
                    f"Recompra interrompida na etapa {stage} ({type(exc).__name__}). "
                    "Estado preservado; inclusão incerta não será repetida automaticamente. "
                    "Confira logs/nexoflow_recompra.log e logs/recompra_audit.jsonl."
                ) from None
            # Se uma chamada concluída atravessou a meia-noite, seus resultados
            # conhecidos já estão persistidos antes de interromper a execução.
            check_day()
        state_dirty |= _finish_selection(review, state, profile, summary)
        if state_dirty:
            atomic_json(state_path, state)
    if pending_report_path is not None:
        pending_counts = Counter(event["status"] for event in pending_events)
        deferred = (review.get("selection") or {}).get("adiados_base_geral", 0)
        if deferred:
            pending_counts["BASE_GERAL_INDISPONIVEL"] += deferred
        report_path = Path(pending_report_path)
        report_path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        atomic_json(
            report_path,
            {
                "schema": 1,
                "execution_id": execution_id,
                "started_at": now.isoformat(),
                "finished_at": now_fn().isoformat(),
                "aplicacao_concluida": True,
                **({"reservas_farma_sha256": reservas.sha256} if reservas.sha256 else {}),
                "resultado": dict(summary),
                "escritas_confirmadas": write_metrics.snapshot(),
                "pendencias_por_motivo": dict(pending_counts),
                "pendencias": pending_events,
                "proxima_acao": "Gerar nova revisão para revalidar as pendências; não reaplicar a revisão antiga.",
            },
        )
    if pending_events:
        logging.warning(
            "Recompra: aplicação concluída com %s pendência(s); motivos=%s. "
            "Alterações confirmadas preservadas; pendências serão revalidadas na próxima revisão.",
            len(pending_events),
            dict(Counter(event["status"] for event in pending_events)),
        )
    logging.info(
        "Recompra escritas confirmadas na Weni: %s; atualizações somente no checkpoint=%s.",
        write_metrics.snapshot(),
        summary.get("estado_local", 0),
    )
    logging.info(
        "Recompra aplicação: contatos=%s; duração=%.1fs; resultados=%s; cache=%s; HTTP=%s.",
        len(review["plans"]),
        monotonic() - started,
        dict(summary),
        reads.metrics(),
        http_requests(farm),
    )
    return dict(summary)
