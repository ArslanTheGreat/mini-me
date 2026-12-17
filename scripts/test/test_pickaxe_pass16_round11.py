"""Pass 16 round 11: PickaxeClip.patternStep normalizes a corrupted nextStage before the pause reset."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round11Test(unittest.TestCase):
    def test_pattern_step_normalizes_next_stage(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        step = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        block = "local nextStage = tonumber(state.nextStage)"
        clamp_line = "state.nextStage = math.clamp(math.floor(nextStage), 1, #PickaxeClip.STRIKES)"
        self.assertIn(block, step)
        self.assertIn(clamp_line, step)
        self.assertIn("if nextStage == math.huge or nextStage == -math.huge then", step)
        self.assertIn("if not nextStage or not (nextStage >= 1) then", step)
        self.assertLess(step.index(block), step.index(clamp_line))
        self.assertLess(step.index(clamp_line), step.index("state.idle += step"))
        self.assertLess(step.index(clamp_line), step.index("if state.nextStage ~= 1 and state.idle >= PickaxeClip.PATTERN_RESET_SECONDS - PATTERN_EPS then"))


if __name__ == "__main__":
    unittest.main()
