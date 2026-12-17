"""Pass 7 round 3: PickaxeHit.inRange falls back on a NaN or non-positive reach."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round03Test(unittest.TestCase):
    def test_in_range_sanitizes_reach(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeHit.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeHit.inRange(distance: any, facing: any, reach: any?)"):code.index("function PickaxeHit.powerMeets(power: any, required: any)")]
        self.assertIn("local maxReach = tonumber(reach)", fn)
        self.assertIn("if not maxReach or not (maxReach > 0) then", fn)
        self.assertIn("maxReach = PickaxeHit.REACH", fn)
        self.assertNotIn("tonumber(reach) or PickaxeHit.REACH", fn)
        self.assertLess(fn.index("if not maxReach or not (maxReach > 0) then"), fn.index("return d <= maxReach and f > PickaxeHit.FACING_MIN"))


if __name__ == "__main__":
    unittest.main()
