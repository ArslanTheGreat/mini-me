"""Pass 48 round 01: PickaxeHit.inRange refuses a malformed REACH constant."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round01Test(unittest.TestCase):
    def test_round_01(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.inRange(distance: any, facing: any, reach: any?): boolean"):code.index("function PickaxeHit.powerMeets(power: any, required: any)")]
        guard = 'if type(PickaxeHit.REACH) ~= "number" or PickaxeHit.REACH ~= PickaxeHit.REACH or math.abs(PickaxeHit.REACH) == math.huge or PickaxeHit.REACH <= 0 then'
        read = "local maxReach = tonumber(reach)"
        self.assertIn(guard, fn)
        self.assertIn("PickaxeHit.REACH = 13", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
