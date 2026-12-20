"""Target 3 fit at 320 px: fit rows carry size, box, width, wrap and clip fields; wrapped ability lines stay inside the page box."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round12(self) -> None:
        data = audit_result(self)
        fit = data["fit"]
        names = [r for r in fit["rows"] if r["category"] == "name"]
        self.assertGreaterEqual(len(names), 43)
        ability = [r for r in fit["rows"] if r["category"] == "ability_sentence"]
        self.assertEqual(len(ability), 43)
        for row in ability:
            self.assertTrue(row["wrapped"])
            self.assertEqual(row["box_w"], 219.8)
            self.assertEqual(row["box_h"], 95.2)
            self.assertLessEqual(row["lines"], 2)
            self.assertFalse(row["clips"])
        wrapped_ids = {r["id"] for r in ability if r["wrapped_lines"] and r["wrapped_lines"] > 1}
        self.assertGreater(len(wrapped_ids), 15)
        self.assertEqual(set(fit["wrapped"]), wrapped_ids)
        self.assertEqual(len([r for r in fit["rows"] if r["category"] == "look_sentence"]), 0)
        self.assertEqual(len(fit["not_drawn"]), 43)


if __name__ == "__main__":
    unittest.main(verbosity=2)
