"""Rejoin keeps exactly the met pair with no duplicate"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_rejoin_no_duplicate(self) -> None:
        doc_text(self)
        e2e_text(self)
        rows = roster_rows()
        target = target_row(rows)
        cards = stub_profile(rows)
        cards["met"][target["id"]] = True
        cards["party"] = [target["id"], "mica"]
        profile = {"cards": None}
        copy_persist(cards, profile)
        rejoin = saved_model(profile, rows)
        self.assertEqual(len(rejoin["party"]), 2)
        self.assertEqual(len(set(rejoin["party"])), 2)
        self.assertEqual(set(g for g, v in rejoin["met"].items() if v), {"mica", target["id"]})
        r = e2e_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("PARTY 2 unique", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
