"""Pass 8 round 1: PickaxeClip.sampleR6Keys sanitizes a nil or NaN time."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round01Test(unittest.TestCase):
    def test_sample_r6_keys_sanitizes_nan_time(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sampleR6Keys(keys, time: number)"):code.index("function PickaxeClip.sampleR6(time: number)")]
        self.assertIn("local t = tonumber(time)", fn)
        self.assertIn("if not t or t ~= t then", fn)
        self.assertIn("t = 0", fn)
        self.assertIn("t = math.clamp(t, 0, PickaxeClip.LENGTH)", fn)
        self.assertNotIn("math.clamp(time, 0, PickaxeClip.LENGTH)", fn)


if __name__ == "__main__":
    unittest.main()
