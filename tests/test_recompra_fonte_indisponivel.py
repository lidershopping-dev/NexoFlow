"""Falha geral não pode invalidar o índice inteiro de Recompra."""

import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path
from unittest.mock import Mock, patch

from farmalider_client import FarmaliderClient, FarmaliderError
from recompra import apply_review, make_review
from recompra_incremental import select_contacts
from tests.test_recompra import NOW, STRUCTURE, fixture


class FonteGeralTests(unittest.TestCase):
    def setUp(self):
        self.farm = FarmaliderClient("synthetic")
        self.addCleanup(self.farm.close)
        self.enterContext(patch("customer_observations.record_directory"))

    def test_falha_da_base_nao_invalida_confirmados_e_retomada_compara_a_fonte(self):
        from tests.test_recompra_incremental_selection import (
            IncrementalSelectionTests as Base,
        )

        c, _, _, structure, _, state, _ = Base().baseline()
        from tests.test_farmalider_customers import customer_snapshot

        original = deepcopy(state)
        for payload in (FarmaliderError("privado"), [], [{"cliente": {}}]):
            self.farm.reset_execution_reads()
            with patch.object(self.farm, "_request_json", side_effect=[payload]) as api:
                selected, _, info = select_contacts(
                    [c], self.farm, structure, state, NOW
                )
                self.assertEqual(selected, [])
                self.assertEqual(info["adiados_base_geral"], 1)
                self.assertEqual(info["unchanged"], 0)
                self.assertNotIn("privado", str(info))
                self.assertEqual(api.call_count, 1)
                self.assertEqual(state, original)
        self.farm.reset_execution_reads()
        with patch.object(
            self.farm, "_request_json", return_value=[customer_snapshot()]
        ):
            self.assertEqual(
                select_contacts([c], self.farm, structure, state, NOW)[0], []
            )
            changed = deepcopy(c)
            changed["name"] = "Alterado"
            self.assertEqual(
                select_contacts([changed], self.farm, structure, state, NOW)[0],
                [changed],
            )

    def test_grupo_recusa_e_duplicata_preservados_sem_consulta_individual(self):
        contacts = [fixture(24)[0] for _ in range(5)]
        for i, c in enumerate(contacts):
            c["uuid"] = str(i)
            c["groups"] = []
        contacts[0]["groups"] = [{"uuid": STRUCTURE["group_uuid"]}]
        contacts[1]["fields"]["marketing_opt_in"] = "recusado"
        contacts[3]["uuid"] = contacts[2]["uuid"]
        with patch.object(self.farm, "_request_json", return_value=[]) as api:
            selected, _, counts = select_contacts(
                contacts, self.farm, STRUCTURE, {}, NOW
            )
        self.assertEqual([c["uuid"] for c in selected], ["0", "1", "2", "2"])
        self.assertEqual(counts["adiados_base_geral"], 1)
        self.assertEqual(api.call_count, 1)

    def test_indisponibilidade_nao_avanca_cursor_nem_escreve_na_weni(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "estado.json"
            weni = Mock()
            contact = fixture(24)[0]
            contacts = [dict(contact, uuid=str(i), groups=[]) for i in range(28871)]
            with patch.object(self.farm, "_request_json", return_value=[]) as api:
                selected, _, selection = select_contacts(
                    contacts, self.farm, STRUCTURE, {}, NOW
                )
            self.assertEqual(api.call_count, 1)
            self.assertEqual(selected, [])
            self.assertEqual(selection["adiados_base_geral"], len(contacts))
            report = Path(tmp) / "report.json"
            review = make_review([], STRUCTURE, now=NOW)
            review["selection"] = dict(
                complete=True,
                full_refresh=True,
                cursor=NOW.isoformat(),
                contact_uuids=[],
                **selection,
            )
            result = apply_review(
                review,
                weni,
                self.farm,
                state_path=path,
                pending_report_path=report,
                audit_path=Path(tmp) / "audit.jsonl",
                now_fn=lambda: NOW,
                read_structure=lambda _: STRUCTURE,
            )
            self.assertEqual(result["consultas_pendentes"], 28871)
            self.assertEqual(result["falhas_base_geral"], 1)
            data = json.loads(report.read_text())
            self.assertEqual(
                data["pendencias_por_motivo"], {"BASE_GERAL_INDISPONIVEL": 28871}
            )
            self.assertEqual(data["pendencias"], [])
            self.assertFalse(path.exists())
            self.assertEqual(weni.mock_calls, [])
