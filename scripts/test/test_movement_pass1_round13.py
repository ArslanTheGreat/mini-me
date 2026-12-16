"""Movement audit pass 1 round 13: MovePose reads the direction bank and publishes outBank.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
POSE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MovePose.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round13Test(unittest.TestCase):
    def test_direction_bank_is_wired_into_pose_output(self) -> None:
        code = strip_comments(POSE.read_text(encoding="utf-8"))
        step = code[code.index("function MovePose.step"):code.index("MovePose.STEP_LIFT")]
        self.assertIn("state.bank = MovePose.easePose(state.bank, angles.bank, dt)", step)
        self.assertIn("state.outBank = state.bank * (if moving then moving01 else 0)", step)
        self.assertNotIn("state.bank = MovePose.easePose(state.bank, 0, dt)", step)
        self.assertNotIn("state.outBank = 0", step)


if __name__ == "__main__":
    unittest.main()
