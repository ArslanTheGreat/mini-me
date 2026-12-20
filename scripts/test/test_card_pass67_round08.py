"""Target 3 full party swap on phone keeps three unique valid members with no ghost slot."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass67_pin import *

class T(unittest.TestCase):
    def test_full_party_swap_unique(self) -> None:
        doc = report_text(self)
        met = {"mica": True, "anwe": True, "coby": True, "greta": True}
        party = ["mica", "anwe", "coby"]
        proposed = swap_list(party, "greta", met)
        self.assertEqual(proposed, ["greta", "mica", "anwe"])
        cleaned = party_clean(proposed, met)
        self.assertEqual(len(cleaned), 3)
        self.assertEqual(len(set(cleaned)), 3)
        self.assertIn("greta", cleaned)
        self.assertNotIn("coby", cleaned)
        # client dirty list with duplicate and ghost slots is cleaned by server
        dirty = ["greta", "greta", "mica", "ghost", "coby"]
        cleaned2 = party_clean(dirty, met)
        self.assertEqual(len(cleaned2), len(set(cleaned2)))
        self.assertEqual(cleaned2, ["greta", "mica", "coby"])
        self.assertIn("no duplicate card", doc.lower())
        self.assertIn("no ghost slot", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
