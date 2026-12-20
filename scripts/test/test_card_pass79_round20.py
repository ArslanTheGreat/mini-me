"""Close-out: docs/CARD-AUDIT-PASS79.md and 20 pass 79 TEST ONLY ledger rows exist without Studio Play frames."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass79_pin import (ROOT, ROSTER, ART, MAP_ART, CLIENT, SERVER, COMP, TRUTH, MAP_TRUTH,
    GROUND_SERVER, AUDIT, REPORT, TEXT_DOC, LEDGER, BETA_ROOT, MAP_ROOT, ASSETS, MAP_ASSETS,
    read, load_audit, audit_result, json_run, roster_look_rows, expected_look)


class T(unittest.TestCase):
    def test_round20(self) -> None:
        load_audit(self)
        self.assertTrue(REPORT.is_file(), "docs/CARD-AUDIT-PASS79.md must exist")
        report = read(REPORT)
        for token in ("TEST ONLY", "0 Studio Play frames", "Target 1", "Target 2", "Target 3", "Target 4",
                      "card_text_audit.py", "fail-first.log", "focused.log", "card-suite.log"):
            self.assertIn(token, report)
        ledger = read(LEDGER)
        rows = [line for line in ledger.splitlines() if line.startswith("| card audit pass 79 |")]
        self.assertGreaterEqual(len(rows), 20, len(rows))
        for line in rows:
            self.assertIn("TEST ONLY", line)
        self.assertTrue(any("| 20 |" in line for line in rows), rows[-1] if rows else "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
