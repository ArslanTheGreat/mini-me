"""Pass 2 round 13: PreSimulation cleans anchors and restores pose for a destroyed character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


class PickaxePass2Round13Test(unittest.TestCase):
    def test_removed_character_branch_clears_state_and_releases(self) -> None:
        code = SWING.read_text(encoding="utf-8")
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        start = loop.index("if not character.Parent then")
        branch = loop[start:loop.index("continue", start) + len("continue")]
        self.assertIn("PickaxeSwing.release(character)", branch)
        self.assertIn("active[character] = nil", branch)
        self.assertIn("anchors[character] = nil", branch)
        self.assertLess(branch.index("anchors[character] = nil"), branch.index("continue"))


if __name__ == "__main__":
    unittest.main()
