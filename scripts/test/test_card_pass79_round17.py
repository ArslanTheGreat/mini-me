"""Target 1 and 4: all 43 look sentences come from real Roster look data, are unique and are marked not drawn on the phone."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round17(self) -> None:
        data = audit_result(self)
        rows = roster_look_rows()
        self.assertEqual(len(rows), 43)
        by_id = {g["id"]: g for g in data["inventory"]["girls"]}
        looks = []
        for row in rows:
            expected = expected_look(row)
            self.assertEqual(by_id[row["id"]]["look_sentence"], expected, row["id"])
            looks.append(expected)
        self.assertEqual(len(set(looks)), 43)
        self.assertEqual(data["counts"]["look_sentences"], 43)
        self.assertEqual(data["faults"]["roster"], [])
        doc = read(TEXT_DOC)
        self.assertIn("43 look sentences", doc)
        self.assertIn("not drawn on the phone", doc.lower())
        self.assertEqual(len(data["fit"]["not_drawn"]), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
