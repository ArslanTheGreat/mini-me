"""One short plain-words Arslan summary section"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_arslan_summary_section(self) -> None:
        doc = doc_text(self)
        sec = summary_section(doc)
        self.assertTrue(sec, "doc must have one '## For Arslan' section")
        self.assertIn("43", sec)
        self.assertIn("72", sec)
        low = sec.lower()
        for word in ("owner", "studio", "owe", "plain"):
            self.assertIn(word, low, word)
        self.assertGreaterEqual(len([l for l in sec.splitlines() if l.strip().startswith("- ")]), 6)
        self.assertGreaterEqual(len(sec.split()), 80)
        self.assertLess(len(sec.split()), 900)
        self.assertNotIn("`", sec)


if __name__ == "__main__":
    unittest.main(verbosity=2)
