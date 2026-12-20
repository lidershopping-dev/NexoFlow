import os
import sys
import unittest
from unittest.mock import MagicMock, patch

import run_webhook
import run_webhook_pedidos


class EnderecoLocal(unittest.TestCase):
    def executar(self, env):
        for modulo in (run_webhook, run_webhook_pedidos):
            servidor = MagicMock()
            with patch.dict(os.environ, env, clear=True), patch.dict(
                sys.modules, {"uvicorn": servidor}
            ), patch.object(modulo, "configure_proxy"), patch("builtins.print"):
                yield modulo.run(), servidor.run

    def test_padrao(self):
        for resultado, executar in self.executar({}):
            self.assertEqual(resultado, 0)
            self.assertEqual(executar.call_args.kwargs["host"], "127.0.0.1")
            self.assertEqual(executar.call_args.kwargs["port"], 8000)
            self.assertFalse(executar.call_args.kwargs["access_log"])

    def test_ipv6_e_porta(self):
        env = {"NEXOFLOW_WEBHOOK_HOST": "::1", "NEXOFLOW_WEBHOOK_PORT": "9000"}
        for resultado, executar in self.executar(env):
            self.assertEqual(resultado, 0)
            self.assertEqual(executar.call_args.kwargs["host"], "::1")
            self.assertEqual(executar.call_args.kwargs["port"], 9000)

    def test_falha_fechada(self):
        for env in (
            {"NEXOFLOW_WEBHOOK_HOST": ""},
            {"NEXOFLOW_WEBHOOK_HOST": "http://exemplo.test"},
            {"NEXOFLOW_WEBHOOK_PORT": "65536"},
            {"NEXOFLOW_WEBHOOK_PORT": "0"},
            {"NEXOFLOW_WEBHOOK_PORT": " 8x"},
        ):
            for resultado, executar in self.executar(env):
                self.assertNotEqual(resultado, 0)
                executar.assert_not_called()
