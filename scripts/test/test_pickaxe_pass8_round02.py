"""Pass 8 round 2: PickaxeClip.patternStep sanitizes a nil or NaN dt."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round02Test(unittest.TestCase):
    def test_pattern_step_sanitizes_nan_dt(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        self.assertIn("local step = tonumber(dt)", fn)
        self.assertIn("if not step or step ~= step or step < 0 then", fn)
        self.assertIn("step = 0", fn)
        self.assertLess(fn.index("step = 0"), fn.index("state.idle += step"))
        self.assertNotIn("math.max(dt or 0, 0)", fn)


if __name__ == "__main__":
    unittest.main()
