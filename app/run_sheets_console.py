"""Seleciona o segmento antes de carregar a configuração do armazenamento."""

from ds_backend.contract import reject_google_sheets


def run(argv=None, *, input_fn=input):
    reject_google_sheets()


if __name__ == "__main__":
    try:
        run()
    except ValueError as error:
        print(f"[ERRO] {error}. Use nexo armazenamento postgres --help.")
        raise SystemExit(2) from None
