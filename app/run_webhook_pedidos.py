from __future__ import annotations

import sys

from proxy_config import configure_proxy
from webhook_runtime import webhook_bind


def run() -> int:
    try:
        host, port = webhook_bind()
    except ValueError:
        print("[ERRO] Confira NEXOFLOW_WEBHOOK_HOST e NEXOFLOW_WEBHOOK_PORT.")
        return 1
    status = configure_proxy()
    print(f"[INFO] Proxy: {status.safe_summary}")

    try:
        import uvicorn
    except ImportError:
        print(
            "[ERRO] Dependências do webhook não instaladas. "
            "Quando formos ativar, execute: "
            ".venv\\Scripts\\python.exe -m pip install "
            "-r dependencias/requirements-webhook.txt"
        )
        return 1

    uvicorn.run(
        "webhook_pedidos:app",
        host=host,
        port=port,
        access_log=False,
        reload=False,
    )
    return 0


if __name__ == "__main__":
    sys.exit(run())
