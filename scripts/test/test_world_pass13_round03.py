"""World pass 13 round 3: SprintBar.update reads the character root inside pcall.

Fresh fault: update() called character:FindFirstChild on player.Character without a pcall, so a
malformed character value errored the RenderStepped update before the bar could fall back.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "SprintBar.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "SprintBar.luau"


class T(unittest.TestCase):
    def test_update_guards_character_lookup(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("local function update()"):s.index("local function show(")]
            self.assertIn("local okChar, root = pcall(function()", block, str(p))
            self.assertIn("if not okChar then\n\t\troot = nil\n\tend", block, str(p))
            self.assertNotIn('local root = character and character:FindFirstChild("HumanoidRootPart")', block, str(p))
            self.assertLess(block.index("local okChar, root = pcall"), block.index("if lastAdornee ~= root"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
