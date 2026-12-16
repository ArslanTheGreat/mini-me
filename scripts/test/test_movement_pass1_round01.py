"""Movement audit pass 1 round 1: playback rate comes from LocomotionSet.RATE.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MovePoseRunner.luau"
SET = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "LocomotionSet.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round01Test(unittest.TestCase):
    def test_play_clips_uses_locomotion_set_rate(self) -> None:
        runner = strip_comments(RUNNER.read_text(encoding="utf-8"))
        play = runner[runner.index("function MovePoseRunner.playClips"):runner.index("MovePoseRunner.QUIET_SPEED")]
        self.assertIn("wanted:Play(0, 1, LocomotionSet.RATE[state] or 1)", play)
        self.assertNotIn("wanted:Play(0, 1, 1)", play)
        locomotion_set = strip_comments(SET.read_text(encoding="utf-8"))
        self.assertIn("walk = 1.125", locomotion_set)
        self.assertIn("run = 1.625", locomotion_set)


if __name__ == "__main__":
    unittest.main()
