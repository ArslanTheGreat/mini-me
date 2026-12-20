"""close-out docs mention pass 76 and repo assets folder still only README.txt"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass76_pin import *

class T(unittest.TestCase):
    def test_round20(self) -> None:
        for path in (HANDOFF, CURRENT, WHERE, QUEUE):
            text = read(path)
            self.assertIn("pass 76", text.lower(), str(path))
            self.assertIn("CARD-ART-CONTRACT.md", text, str(path))
        names = sorted(p.name for p in ASSETS.iterdir())
        self.assertEqual(names, ["README.txt"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
