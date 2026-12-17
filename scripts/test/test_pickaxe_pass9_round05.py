"""Pass 9 round 5: PickaxeSwing PreSimulation releases a swing when health is NaN."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round05Test(unittest.TestCase):
    def test_presim_releases_nan_health(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        loop = code[code.index("RunService.PreSimulation:Connect(function(dt)"):code.index("function PickaxeSwing.stop(character)")]
        old = 'if hum and type(hum.Health) == "number" and hum.Health <= 0 then'
        new = 'if hum and type(hum.Health) == "number" and not (hum.Health > 0) then'
        self.assertIn(old, loop)
        self.assertIn(new, loop)
        self.assertLess(loop.index(old), loop.index(new))
        self.assertLess(loop.index(new), loop.index("local step = tonumber(dt)"))


if __name__ == "__main__":
    unittest.main()
