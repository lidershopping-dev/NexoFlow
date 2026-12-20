"""Recalcula as tabelas comerciais usando o histórico do armazenamento do perfil."""

from __future__ import annotations

import argparse
import logging
from datetime import datetime
from zoneinfo import ZoneInfo


def run(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Atualiza os indicadores do NexoFlow Métricas no PostgreSQL."
    )
    parser.add_argument("--inicio", help="Início do período ABC, AAAA-MM-DD")
    parser.add_argument("--fim", help="Fim do período ABC, AAAA-MM-DD")
    args = parser.parse_args(argv)
    from bi_preflight import (
        BIContinuationPending,
        check_replacements,
        looker_replacements,
    )
    from looker_bi import build_looker_tables, reporting_period

    now = datetime.now(ZoneInfo("America/Belem"))
    # Validar antes de abrir qualquer conexão ou criar uma aba.
    start, end = reporting_period(now.date().isoformat(), args.inicio, args.fim)
    from proxy_config import configure_proxy

    configure_proxy()
    from project_paths import load_private_settings

    secrets = load_private_settings()
    from google_sheets import GoogleSheetsStore
    from logging_config import configure_logging

    configure_logging()
    from ds_backend.client import POSTGRES_LABEL
    from ds_backend.runtime import complete, open_store

    store = open_store(secrets, GoogleSheetsStore, purpose="bi")
    try:
        logging.info("NexoFlow Métricas: origem e destino das tabelas: %s.", POSTGRES_LABEL)
        _, base, _ = store.load_base_snapshot()
        orders, items = store.load_order_records(), store.load_order_item_records()
        tables = build_looker_tables(
            base,
            orders,
            items,
            snapshot_date=now.date().isoformat(),
            updated_at=now.isoformat(timespec="seconds"),
            period_start=start,
            period_end=end,
            history_observed_since=store.get_control("historico_observado_desde"),
        )
        check_replacements(store, looker_replacements(store, tables))
        store.migrate_bi_summary_numbers()
        store.replace_looker_tables(tables)
        complete(store)
        logging.info(
            "Tabelas comerciais atualizadas para %s a %s. Histórico operacional preservado.",
            start,
            end,
        )
    except BIContinuationPending as exc:
        logging.warning("[PENDÊNCIA] %s", exc)
        return 3
    finally:
        store.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
