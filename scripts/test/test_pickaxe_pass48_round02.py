"""Pass 48 round 02: PickaxeHit.inRange refuses a malformed FACING_MIN constant."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass48Round02Test(unittest.TestCase):
    def test_round_02(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.inRange(distance: any, facing: any, reach: any?): boolean"):code.index("function PickaxeHit.powerMeets(power: any, required: any)")]
        guard = 'if type(PickaxeHit.FACING_MIN) ~= "number" or PickaxeHit.FACING_MIN ~= PickaxeHit.FACING_MIN or math.abs(PickaxeHit.FACING_MIN) == math.huge then'
        read = "return d <= maxReach and f > PickaxeHit.FACING_MIN"
        self.assertIn(guard, fn)
        self.assertIn("PickaxeHit.FACING_MIN = 0.1", fn[fn.index(guard):fn.index(read)])
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
