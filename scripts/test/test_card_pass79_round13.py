"""Target 4 docs/CARD-TEXT-AUDIT.md exists with one table per problem class and a fixes list."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round13(self) -> None:
        self.assertTrue(TEXT_DOC.is_file(), "docs/CARD-TEXT-AUDIT.md must exist")
        doc = read(TEXT_DOC)
        data = audit_result(self)
        for heading in ("Spelling", "Placeholder", "Roster data match", "Mixed style", "Nil or empty",
                        "320 px fit", "Fixes", "Taste calls for Arslan"):
            self.assertIn(heading, doc)
        self.assertGreaterEqual(doc.count("|"), 80)
        self.assertIn(str(len(data["inventory"]["girls"])), doc)
        self.assertIn("43 look sentences", doc)
        self.assertIn("0 clipped", doc)
        self.assertIn("card_text_audit.py --write", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
