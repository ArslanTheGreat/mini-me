"""Pass 8 round 5: PickaxeSwing PreSimulation sanitizes a NaN or negative dt."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round05Test(unittest.TestCase):
    def test_presim_sanitizes_bad_dt(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        self.assertIn("local step = tonumber(dt)", loop)
        self.assertIn("if not step or step ~= step or step < 0 then", loop)
        self.assertIn("step = 0", loop)
        self.assertIn("state.elapsed += step", loop)
        self.assertNotIn("state.elapsed += dt", loop)
        self.assertLess(loop.index("step = 0"), loop.index("state.elapsed += step"))


if __name__ == "__main__":
    unittest.main()
