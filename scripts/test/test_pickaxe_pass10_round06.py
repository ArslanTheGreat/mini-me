"""Pass 10 round 6: PickaxeClip.patternTap and patternStep normalize a corrupted activeStage."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round06Test(unittest.TestCase):
    def test_pattern_active_stage_normalized(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        tap = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)")]
        step = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        guard = "if not activeStage or not (activeStage >= 0) or activeStage == math.huge then"
        for fn in (tap, step):
            self.assertIn("local activeStage = tonumber(state.activeStage)", fn)
            self.assertIn(guard, fn)
            self.assertIn("activeStage = 0", fn)
            self.assertIn("state.activeStage = math.floor(activeStage)", fn)
        self.assertLess(tap.index("state.activeStage = math.floor(activeStage)"), tap.index("if state.activeStage ~= 0 then"))
        self.assertLess(step.index("state.activeStage = math.floor(activeStage)"), step.index("state.idle += step"))


if __name__ == "__main__":
    unittest.main()
