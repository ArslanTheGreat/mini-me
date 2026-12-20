"""Pickaxe feel pass 116 round 03: direct Studio class evidence and known place counts (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round03Test(unittest.TestCase):

    def test_round03(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        d = txt(DOC)
        for token in ("125", "extracted/village/village-datamodel.json", "enabled=True", "Workspace/Tools", "Server/Top", "Client/Top", "Main.client", "Main.server", "StarterPlayerScripts/BetaClient"):
            self.assertIn(token, d)
        self.assertIn("33", d)

if __name__ == "__main__":
    unittest.main(verbosity=2)
