"""Pass 63 round 10: the report records the starter and fresh-save met/owned guarantee."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass63_pin import *

class T(unittest.TestCase):
    def test_report_starter_and_source_guards(self) -> None:
        server = read(SERVER)
        self.assertIn('local STARTER = "mica"', server)
        blank = between(server, "local function blank()", "local function saved(player)")
        self.assertIn("local met, bond, mode, revealed = { [STARTER] = true }", blank)
        self.assertIn("party = { STARTER }", blank)
        saved = between(server, "local function saved(player)", "local function of(player)")
        self.assertIn("met[STARTER] = true", saved)
        doc = report_text(self)
        self.assertIn("Starter: mica is met and owned on a fresh save", doc)

if __name__ == "__main__":
    unittest.main(verbosity=2)
