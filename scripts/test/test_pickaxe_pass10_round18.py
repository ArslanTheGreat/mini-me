"""Pass 10 round 18: PickaxeHit.inRange rejects negative or non-finite distance, facing and reach."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round18Test(unittest.TestCase):
    def test_in_range_rejects_negative_and_non_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.inRange(distance: any, facing: any, reach: any?)"):code.index("function PickaxeHit.powerMeets(power: any, required: any)")]
        self.assertIn("if not maxReach or not (maxReach > 0) then", fn)
        self.assertIn("if maxReach == math.huge then", fn)
        guard = "if d ~= d or f ~= f or d < 0 or d == math.huge or d == -math.huge or f == math.huge or f == -math.huge then"
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if maxReach == math.huge then"), fn.index("local d = tonumber(distance)"))
        self.assertLess(fn.index("if not d or not f then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("return d <= maxReach and f > PickaxeHit.FACING_MIN"))


if __name__ == "__main__":
    unittest.main()
