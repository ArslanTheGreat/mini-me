"""Pass 4 round 18: PickaxeSwing PreSimulation releases a swing when the Humanoid dies mid-swing."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round18Test(unittest.TestCase):
    def test_presim_releases_dead_humanoid(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        self.assertIn('local hum = character:FindFirstChildOfClass("Humanoid")', loop)
        self.assertIn('if hum and type(hum.Health) == "number" and hum.Health <= 0 then', loop)
        self.assertIn("PickaxeSwing.release(character)", loop)
        self.assertIn("active[character] = nil", loop)
        self.assertIn("continue", loop)
        self.assertLess(loop.index("if not character.Parent then"), loop.index('if hum and type(hum.Health) == "number" and hum.Health <= 0 then'))


if __name__ == "__main__":
    unittest.main()
