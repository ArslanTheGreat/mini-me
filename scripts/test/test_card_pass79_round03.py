"""Target 2 Roster match: names, families, roles, rarities, ability names and sentences agree with Roster data."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round03(self) -> None:
        data = audit_result(self)
        self.assertEqual(data["faults"]["roster"], [])
        girls = data["inventory"]["girls"]
        self.assertEqual(len(girls), 43)
        self.assertEqual(len({g["id"] for g in girls}), 43)
        self.assertEqual(len({g["name"] for g in girls}), 43)
        for g in girls:
            self.assertIn(":", g["ability_sentence"], g["id"])
            head, rest = g["ability_sentence"].split(":", 1)
            self.assertEqual(head.strip(), g["ability_name"], g["id"])
            self.assertTrue(rest.strip(), g["id"])
            self.assertTrue(g["ability_sentence"].endswith("."), g["id"])
            self.assertIn(g["family"], data["inventory"]["families"], g["id"])
            self.assertIn(g["rarity"], data["inventory"]["rarities"], g["id"])
        self.assertEqual(set(data["inventory"]["rank_letters"].keys()), set(data["inventory"]["rarities"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
