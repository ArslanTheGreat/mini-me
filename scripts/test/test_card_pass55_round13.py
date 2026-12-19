"""Pass 55 round 13: crest offset named and right."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass55_pin import *
from card_pass55_pin import girl_gem_cf, girl_label_offset


class T(unittest.TestCase):
    def test_crest_offset_named_and_right(self) -> None:
        src = read(SERVER)
        self.assertIn('local FIND_CREST_LIFT = 2.4', src)
        self.assertAlmostEqual(girl_gem_cf(src), 2.4, places=3)
        self.assertAlmostEqual(girl_label_offset(src), 3.4, places=3)
        block = src[src.index('gem.CFrame'):src.index('gem.CFrame')+140]
        self.assertIn('FIND_CREST_LIFT', block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
