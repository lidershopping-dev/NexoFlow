"""Provas negativas em uma cópia do kit, sem alterar o checkout."""

import re
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validar_contexto_ia import REQUIRED, validate

ROOT = Path(__file__).resolve().parents[1]
MATRIZ = Path("docs/ai/MATRIZ_PRESERVACAO_AGENTS.md")


class TestDocumentacaoPublica(unittest.TestCase):
    def test_guia_dbeaver_sem_parametros_privados(self):
        guia = ROOT / "docs/planejamento/etapa-3-5/C_POSTGRESQL_DBEAVER.md"
        referencia = re.compile(
            r"\b\d{1,3}(?:\.\d{1,3}){3}\b|\S+@\S+|SHA256:[\w+/]+|"
            r"postgres(?:ql)?://|\bssh\s+-|/(?:srv|opt|root|etc|home)/",
            re.IGNORECASE,
        )
        # A falha nunca deve reproduzir o texto que motivou a rejeição.
        self.assertFalse(bool(referencia.search(guia.read_text(encoding="utf-8"))))


class TestGovernanca(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        for nome in REQUIRED:
            alvo = self.base / nome
            alvo.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / nome, alvo)

    def erros(self):
        return "\n".join(validate(self.base)["erros"])

    def test_matriz_incompleta(self):
        alvo = self.base / MATRIZ
        texto = alvo.read_text(encoding="utf-8")
        alvo.write_text("\n".join(linha for linha in texto.splitlines() if "[L157]" not in linha), encoding="utf-8")
        self.assertIn("matriz: cobertura", self.erros())

    def test_matriz_duplicada(self):
        alvo = self.base / MATRIZ
        texto = alvo.read_text(encoding="utf-8")
        linha = next(linha for linha in texto.splitlines() if "[L157]" in linha)
        alvo.write_text(texto + "\n" + linha, encoding="utf-8")
        self.assertIn("matriz: sobreposição", self.erros())

    def test_fonte_ausente(self):
        (self.base / "docs/ai/PROJECT_CONTEXT.md").unlink()
        self.assertIn("PROJECT_CONTEXT.md: não foi possível", self.erros())

    def test_import_repetido(self):
        with (self.base / "GEMINI.md").open("a", encoding="utf-8") as arquivo:
            arquivo.write("\n@./AGENTS.md\n")
        self.assertIn("GEMINI.md: imports esperados", self.erros())
