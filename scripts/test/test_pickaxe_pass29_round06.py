"""Pass 29 round 6: PickaxeHit.inRange refuses non-number reach, distance or facing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass29Round06Test(unittest.TestCase):
    def test_round_06_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.inRange(distance: any, facing: any, reach: any?): boolean"):code.index("function PickaxeHit.powerMeets")]
        self.assertIn('if type(reach) ~= "number" and type(reach) ~= "string" then', fn)
        self.assertIn('if type(distance) ~= "number" and type(distance) ~= "string" then', fn)
        self.assertIn('if type(facing) ~= "number" and type(facing) ~= "string" then', fn)
        self.assertLess(fn.index('if type(reach) ~='), fn.index("local maxReach = tonumber(reach)"))
        self.assertLess(fn.index('if type(distance) ~='), fn.index("local d = tonumber(distance)"))
        self.assertLess(fn.index('if type(facing) ~='), fn.index("local f = tonumber(facing)"))


if __name__ == "__main__":
    unittest.main()
