"""All eight lane mirror pairs byte-identical and listed"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_mirror_pairs_all_same(self) -> None:
        doc = doc_text(self)
        pairs = mirror_pairs()
        self.assertEqual(len(pairs), 8)
        for name, a, b, same in pairs:
            self.assertTrue(same, f"{name} differs: {a} vs {b}")
            self.assertIn(name, doc, name)
        log = CAPTURES / "mirror.log"
        self.assertTrue(log.is_file(), "captures/card-audit-pass73/mirror.log missing")
        text = read(log)
        for name, a, b, same in pairs:
            self.assertIn(name, text, name)
            self.assertIn("SAME", text)
        self.assertIn("byte-identical", doc.lower())
        self.assertIn("Target 3", doc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
