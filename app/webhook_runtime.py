"""Proteções compartilhadas pelos webhooks opcionais.

O lock serializa requisições no mesmo processo. Ele não coordena outros workers,
servidores ou a sincronização periódica: Google Sheets não oferece uma transação
de leitura e inclusão para esses escritores independentes.
"""

from __future__ import annotations

import hmac
import os
from ipaddress import ip_address
from threading import RLock

WEBHOOK_WRITE_LOCK = RLock()


def shared_secret_matches(expected: str, supplied: str | None) -> bool:
    """Compara o segredo sem rejeitar caracteres UTF-8 ou aceitar valor vazio."""
    if not expected or supplied is None:
        return False
    return hmac.compare_digest(expected.encode("utf-8"), supplied.encode("utf-8"))


def webhook_bind() -> tuple[str, int]:
    """O padrão atende um proxy no próprio host. Outro IP exige configuração explícita."""
    host = str(ip_address(os.environ.get("NEXOFLOW_WEBHOOK_HOST", "127.0.0.1")))
    port = os.environ.get("NEXOFLOW_WEBHOOK_PORT", "8000")
    if not port.isascii() or not port.isdecimal() or not 1 <= int(port) <= 65535:
        raise ValueError("Porta do webhook inválida")
    return host, int(port)
