"""Pass 10 round 5: PickaxeSwing PreSimulation rejects a positive infinite dt."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round05Test(unittest.TestCase):
    def test_presim_rejects_infinite_dt(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        self.assertIn("if not step or step ~= step or step < 0 then", loop)
        self.assertIn("if step == math.huge then", loop)
        self.assertIn("step = 0", loop)
        self.assertLess(loop.index("if step == math.huge then"), loop.index("state.elapsed += step"))
        self.assertNotIn("state.elapsed += dt", loop)


if __name__ == "__main__":
    unittest.main()
