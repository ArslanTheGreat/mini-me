"""Pickaxe feel pass 116 round 08: every leftover experiment is named with evidence (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round08Test(unittest.TestCase):

    def test_round08(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for name in LEFTOVER:
            self.assertIn(name, d)
        for token in ("0 bytes", "/tmp/lunework/clip.rbxmx", "DebugProbe", "FindTruth", "FloorPatch", "RouteScan"):
            self.assertIn(token, d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
