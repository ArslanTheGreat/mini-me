"""All eight lane pairs byte-identical on main"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass74_pin import *

class T(unittest.TestCase):
    def test_all_lane_pairs_byte_identical(self) -> None:
        doc_text(self)
        pairs = mirror_pairs()
        self.assertEqual(len(pairs), 8)
        for name, a, b, same in pairs:
            self.assertTrue(same, f"{name} differs: {a} vs {b}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
