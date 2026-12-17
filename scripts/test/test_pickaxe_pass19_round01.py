"""Pass 19 round 1: PickaxeCarry.step defines the clamped step its swing lean and lift blends use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round01Test(unittest.TestCase):
    def test_step_defines_step_clamped_for_lean_and_lift_blends(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        step = code[code.index("function PickaxeCarry.step(dt)"):code.index("local bound = false")]
        decl = "local stepClamped = step"
        lean = "st.swingLean = smoothValue(st.swingLean, leanTarget, stepClamped, leanBlend)"
        lift = "st.swingLift = smoothValue(st.swingLift, liftTarget, stepClamped, liftBlend)"
        self.assertIn(decl, step)
        self.assertIn(lean, step)
        self.assertIn(lift, step)
        first_use = min(step.index(lean), step.index(lift))
        self.assertLess(step.index(decl), first_use)


if __name__ == "__main__":
    unittest.main()
