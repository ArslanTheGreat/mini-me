"""Close-out is TEST ONLY and summary names owner decisions and Studio checks"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_closeout_test_only_and_summary_owner_studio(self) -> None:
        doc = doc_text(self)
        sec = summary_section(doc)
        low = sec.lower()
        self.assertIn("owner decisions", low)
        self.assertIn("studio checks", low)
        for token in ("TEST ONLY", "0 Studio Play frames", "no Studio writes", "no save", "no publish"):
            self.assertIn(token, doc)
        self.assertTrue(all(same for _, _, _, same in mirror_pairs()))
        e2e_log = read(CAPTURES / "e2e.log")
        self.assertIn("no files written", e2e_log.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
