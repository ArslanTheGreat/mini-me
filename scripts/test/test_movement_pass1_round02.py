"""Movement audit pass 1 round 2: no permanent lean at rest and ease out on release.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MovePose.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round02Test(unittest.TestCase):
    def test_lean_target_is_zero_at_rest_and_out_lean_eases_out(self) -> None:
        pose = strip_comments(POSE.read_text(encoding="utf-8"))
        step = pose[pose.index("function MovePose.step"):pose.index("MovePose.STEP_LIFT")]
        self.assertIn("local leanTarget = if state.trueSpeed > 0.6 then MovePose.leanFor(state.trueSpeed) else 0", step)
        self.assertIn("state.leanSpeed = MovePose.easePose(state.leanSpeed, leanTarget, dt)", step)
        self.assertNotIn("state.leanSpeed = MovePose.easePose(state.leanSpeed, MovePose.leanFor(state.trueSpeed), dt)", step)
        self.assertIn("local leanNow = (state.leanSpeed + beat) * (if moving then moving01 else 0)", step)
        self.assertIn("state.outLean = MovePose.easePose(state.outLean or 0, leanNow, dt)", step)
        self.assertNotIn("state.outLean = (state.leanSpeed + beat) * (if moving then moving01 else 0)", step)


if __name__ == "__main__":
    unittest.main()
