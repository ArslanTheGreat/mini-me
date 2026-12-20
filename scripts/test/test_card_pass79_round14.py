"""Target 4 the doc lists the plain fixes done in lane and each taste call with a one line recommendation."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round14(self) -> None:
        doc = read(TEXT_DOC)
        data = audit_result(self)
        for token in ("Ability", "FindTruth", "Mine mouth", "Bottom of the mine",
                      "Mixed, Black and White", "Cards already started."):
            self.assertIn(token, doc)
        self.assertGreaterEqual(len(data["taste_calls"]), 5)
        for call in data["taste_calls"]:
            self.assertTrue(call["topic"])
            self.assertTrue(call["recommendation"])
            self.assertIn(call["topic"], doc)
        for topic in ("Rarity case", "Role case", "Compact stat", "Hint case", "Dash spacing"):
            self.assertIn(topic, doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
