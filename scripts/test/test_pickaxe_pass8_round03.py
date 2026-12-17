"""Pass 8 round 3: PickaxeClip.strike and nextStage reject a NaN stage."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round03Test(unittest.TestCase):
    def test_strike_and_next_stage_sanitize_nan(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function normalizeStage(stage): number"):code.index("function PickaxeClip.contactFramesText()")]
        self.assertIn("if not n or not (n >= 1) then", fn)
        self.assertIn("local n = normalizeStage(stage)", fn)
        self.assertIn("return PickaxeClip.STRIKES[n], n", fn)
        self.assertIn("return PickaxeClip.PATTERN_NEXT[n]", fn)
        self.assertNotIn("tonumber(stage) or 1", fn)


if __name__ == "__main__":
    unittest.main()
