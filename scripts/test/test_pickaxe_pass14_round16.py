"""Pass 14 round 16: PickaxeClip resets an active stage above the pattern count."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round16Test(unittest.TestCase):
    def test_active_stage_above_pattern_count_resets(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        tap = code[code.index("function PickaxeClip.patternTap(state)"):code.index("function PickaxeClip.patternStep(state, dt: number)")]
        step = code[code.index("function PickaxeClip.patternStep(state, dt: number)"):code.rindex("return PickaxeClip")]
        guard = "if state.activeStage > #PickaxeClip.STRIKES then"
        for fn in (tap, step):
            self.assertIn(guard, fn)
            floor_at = fn.index("state.activeStage = math.floor(activeStage)")
            self.assertLess(floor_at, fn.index(guard))
            self.assertIn("state.activeStage = 0", fn[fn.index(guard):])
        self.assertLess(tap.index(guard), tap.index("if state.activeStage ~= 0 then"))
        self.assertLess(step.index(guard), step.index("state.idle += step"))


if __name__ == "__main__":
    unittest.main()
