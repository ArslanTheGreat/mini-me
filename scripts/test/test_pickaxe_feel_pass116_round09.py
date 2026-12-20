"""Pickaxe feel pass 116 round 09: every parked file is named with real comment evidence (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round09Test(unittest.TestCase):

    def test_round09(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for name in PARKED:
            self.assertIn(name, d)
        for token in ("PARKED", "Kept as a disabled module", "unwired", "file stays because other passes and logs name it", "compatibility stub", "MovementClips"):
            self.assertIn(token, d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
