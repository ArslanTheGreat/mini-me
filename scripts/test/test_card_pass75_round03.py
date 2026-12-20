"""contract states format, ideal size and aspect, largest file, plain words"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass75_pin import *

class T(unittest.TestCase):
    def test_round03(self) -> None:
        doc = contract_text(self)
        self.assertIn("JPEG", doc)
        self.assertIn(".jpg", doc)
        self.assertIn("132 x 200", doc)
        self.assertIn("33:50", doc)
        self.assertIn("0.66", doc)
        self.assertIn("512 KB", doc)
        self.assertNotIn("```", doc)
        rows = contract_rows(doc)
        for girl, parts in rows.items():
            self.assertEqual(parts[3], "JPEG (.jpg)")
            self.assertEqual(parts[4], "132 x 200 px")
            self.assertEqual(parts[5], "33:50 (0.66)")
            self.assertEqual(parts[6], "512 KB")


if __name__ == "__main__":
    unittest.main(verbosity=2)
