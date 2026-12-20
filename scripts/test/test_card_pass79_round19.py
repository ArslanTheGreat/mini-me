"""Target 1 completeness: button, locked, stat, world and error labels are collected from real code with the 43 girls."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round19(self) -> None:
        data = audit_result(self)
        inv = data["inventory"]
        screen = set(inv["screen_labels"])
        for label in ("YOUR CARDS", "tap a card to flip", "CARD", "CLOSE", "Party", "New card",
                      "her card is yours  -  tap to skip"):
            self.assertIn(label, screen, label)
        for label in ("NOT MET", "LOCKED", "HIDDEN", "CARD - NOT MET", "? ? ?", "LV ? - BOND ?%", "Unknown girl",
                      "No ability recorded.", "Ability"):
            self.assertIn(label, inv["locked_labels"] + inv["screen_labels"], label)
        stat_text = " ".join(inv["stat_lines"])
        for word in ("LV", "BOND", "LOCKED", "?"):
            self.assertIn(word, stat_text)
        for line in ("No player.", "A party needs at least one girl.", "Only a card.", "No such girl.",
                     "You have not met her yet.", "Cards state failed.", "Cards party failed.",
                     "Cards mode failed.", "Cards already started."):
            self.assertIn(line, inv["error_lines"], line)
        self.assertGreaterEqual(data["counts"]["screen_strings"], 120)


if __name__ == "__main__":
    unittest.main(verbosity=2)
