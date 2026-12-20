"""Card Audit Pass 80 round 19: docs-only: no player source, protected file, card art or Gemkin data changed."""
from __future__ import annotations
import re, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass80_pin import *


class T(unittest.TestCase):
    def test_round19(self) -> None:
        self.assertTrue(REPORT.is_file(), "pass 80 report must exist")
        for rel, want in SOURCE_HASHES.items():
            self.assertEqual(sha(ROOT / rel), want, rel)
        self.assertEqual(len(list(CARD_ART_BETA.glob("*"))), 1, "no new card art")
        self.assertEqual(len(list(CARD_ART_MAP.glob("*"))), 0, "no new card art")
        report = txt(REPORT)
        for token in ("TEST ONLY", "0 Studio Play frames", "no player source", "Target 1", "Target 2", "Target 3", "Target 4"):
            self.assertIn(token, report)

if __name__ == "__main__":
    unittest.main(verbosity=2)
