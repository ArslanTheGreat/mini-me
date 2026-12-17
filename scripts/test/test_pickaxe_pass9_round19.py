"""Pass 9 round 19: PhysicalMining.strike sanitizes a non-Vector3 or NaN aim before Unit."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round19Test(unittest.TestCase):
    def test_strike_aim_sanitized(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        strike = code[code.index("function PhysicalMining.strike(player: Player, dir: Vector3?)"):code.index("local function ensureStarterRock")]
        self.assertIn('if typeof(aim) ~= "Vector3" then', strike)
        self.assertIn("aim = nil", strike)
        self.assertIn("if aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or aim.Magnitude < 0.1 then", strike)
        self.assertIn("aim = Vector3.new(0, 0, -1)", strike)
        self.assertLess(strike.index('if typeof(aim) ~= "Vector3" then'), strike.index("if not aim or aim.Magnitude < 0.1 then"))
        self.assertLess(strike.index("if aim.X ~= aim.X or aim.Y ~= aim.Y or aim.Z ~= aim.Z or aim.Magnitude < 0.1 then"), strike.index("aim = aim.Unit"))


if __name__ == "__main__":
    unittest.main()
