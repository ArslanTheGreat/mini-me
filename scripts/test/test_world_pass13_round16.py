"""World pass 13 round 16: Landing.landed guards a missing or non-instance character.

Fresh fault: landed called character:FindFirstChildOfClass without checking character was an
Instance, so a nil or malformed character errored the landing handler.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Landing.luau"
M = ROOT / "projects" / "hidden-gems" / "Shared" / "Landing.luau"


class T(unittest.TestCase):
    def test_landed_guards_character(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Landing.landed("):s.index("-- The one call the studio chat makes for landing")]
            guard = 'if not character or typeof(character) ~= "Instance" then\n\t\treturn nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('character:FindFirstChildOfClass("Humanoid")'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
