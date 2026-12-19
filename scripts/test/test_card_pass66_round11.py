"""Target 4 old save party girl stays met and in party; find is already marked met."""
from __future__ import annotations
import math, re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass66_pin import *

class T(unittest.TestCase):
    def test_old_save_party_met(self) -> None:
        doc = report_text(self)
        saved = saved_model({"met": {"mica": True, "anwe": True}, "party": ["anwe", "mica"],
                             "revealed": {"anwe": True}})
        self.assertTrue(saved["met"]["anwe"])
        self.assertEqual(saved["party"], ["anwe", "mica"])
        self.assertTrue(saved["revealed"]["anwe"])
        server = read(SERVER)
        save = between(server, "local function saved(player)", "local function of(player)")
        self.assertIn("if type(id) == \"string\" and Roster.byId[id] and c.met[id] == true then", save)
        self.assertIn("c.met, c.bond, c.mode, c.revealed = met, bond, mode, revealed", save)
        self.assertIn("target 4 already correct", doc.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
