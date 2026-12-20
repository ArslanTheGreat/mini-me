"""Pickaxe feel pass 116 round 17: no deletion, move, rename and protected hashes stay (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round17Test(unittest.TestCase):

    def test_round17(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        for rel in unused_lines():
            self.assertTrue((ROOT / rel).is_file(), f"missing unused file: {rel}")
        import hashlib, json
        for rel in ("projects/hidden-gems-beta/src/shared/Pickaxe.luau", "projects/hidden-gems/Shared/Pickaxe.luau", "projects/hidden-gems-beta/src/shared/Tools.luau", "projects/hidden-gems/Shared/Tools.luau", "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau", "projects/hidden-gems/Shared/PickaxeJuice.luau"):
            self.assertEqual(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:16], {"Pickaxe.luau":"153f021c0278137f","Tools.luau":"9fd4a447163c380d","PickaxeJuice.luau":"3a55f902fdc2262a"}[Path(rel).name])
        hud = json.loads(txt(ROOT / "docs/HUD-READONLY-HASHES.json"))["files"]
        for rel, want in hud.items():
            got = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:16]
            self.assertEqual(got, want[:16] if isinstance(want, str) else want)

if __name__ == "__main__":
    unittest.main(verbosity=2)
