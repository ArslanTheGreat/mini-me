"""Target 1 inventory covers every visible category and the 43 girls from Roster.luau."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round02(self) -> None:
        data = audit_result(self)
        inv = data["inventory"]
        self.assertEqual(inv["rarities"], ["Prism", "Radiant", "Lustrous", "Polished", "Rough"])
        self.assertEqual(inv["families"], ["Ember", "Tide", "Verdant", "Gale", "Umbra", "Radiant"])
        self.assertEqual(set(inv["rank_letters"].values()), {"S", "A", "B", "C", "D"})
        self.assertEqual(len(inv["girls"]), 43)
        self.assertEqual(len(inv["roles"]), 6)
        self.assertEqual(len(inv["zones"]), 6)
        self.assertEqual(len(inv["heritage"]), 43)
        self.assertEqual(data["counts"]["names"], 43)
        self.assertEqual(data["counts"]["ability_names"], 43)
        self.assertEqual(data["counts"]["ability_sentences"], 43)
        self.assertEqual(data["counts"]["look_sentences"], 43)
        self.assertGreaterEqual(data["counts"]["screen_strings"], 120)
        self.assertTrue(any("LV" in s and "BOND" in s for s in inv["stat_lines"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
