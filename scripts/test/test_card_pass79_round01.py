"""Target 1 audit tool exists and prints a JSON inventory taken from the real lane code."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round01(self) -> None:
        data = json_run(self)
        for key in ("inventory", "faults", "fit", "taste_calls", "strings", "source_files"):
            self.assertIn(key, data)
        names = " ".join(data["source_files"])
        for file_name in ("CardArt.luau", "GirlCardsClient.luau", "GirlCards.luau", "FindTruth.luau",
                          "FindGround.luau", "Roster.luau", "CloseButton.luau", "HudLayout.luau"):
            self.assertIn(file_name, names)
        self.assertNotIn("docs/", names.replace("docs/CARD-TEXT-AUDIT.md", ""))
        self.assertIn("spelling", data["faults"])
        self.assertIn("layout_fit", data["faults"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
