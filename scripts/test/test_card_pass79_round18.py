"""Target 3 wrap or clip list: wrapped sentences are listed, none clip, and worst real strings fit at 320 px."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round18(self) -> None:
        data = audit_result(self)
        rows = data["fit"]["rows"]
        name = next(r for r in rows if r["category"] == "name" and r["string"] == "Rook Halloway" and r["context"].startswith("card face"))
        self.assertLessEqual(name["width"], 84.0)
        facts = [r for r in rows if r["category"] == "facts"]
        self.assertTrue(facts)
        self.assertLessEqual(max(r["width"] for r in facts), 219.8)
        zone = next(r for r in rows if r["category"] == "zone" and r["string"] == "Cutting House bench")
        self.assertLessEqual(zone["width"], 132.0)
        self.assertEqual(data["fit"]["clipped"], [])
        self.assertGreater(len(data["fit"]["wrapped"]), 15)
        doc = read(TEXT_DOC)
        self.assertIn("Wrap or clip list", doc)
        self.assertIn("clipped: 0", doc)
        for gid in sorted(data["fit"]["wrapped"])[:10]:
            self.assertIn(gid, doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
