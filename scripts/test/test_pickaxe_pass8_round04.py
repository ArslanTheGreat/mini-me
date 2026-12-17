"""Pass 8 round 4: PickaxeClip.patternTap sanitizes a corrupted nextStage."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round04Test(unittest.TestCase):
    def test_pattern_tap_sanitizes_next_stage(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)")]
        self.assertIn("local raw = tonumber(state.nextStage)", fn)
        self.assertIn("if not raw or not (raw >= 1) then", fn)
        self.assertIn("raw = 1", fn)
        self.assertIn("local stage = math.clamp(math.floor(raw), 1, #PickaxeClip.STRIKES)", fn)
        self.assertLess(fn.index("local stage = math.clamp"), fn.index("state.activeStage = stage"))


if __name__ == "__main__":
    unittest.main()
