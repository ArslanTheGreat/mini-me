"""Movement audit pass 1 round 12: clip state uses hysteresis across the walk/run boundary.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNNER = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MovePoseRunner.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def clip_state(body_speed: float, previous: str | None) -> str:
    if body_speed >= 19 or (previous == "run" and body_speed >= 17):
        return "run"
    return "walk"


class MovementPass1Round12Test(unittest.TestCase):
    def test_clip_state_has_walk_run_hysteresis(self) -> None:
        code = strip_comments(RUNNER.read_text(encoding="utf-8"))
        tick = code[code.index("function MovePoseRunner.tick"):code.index("MovePoseRunner.stepLiftTarget")]
        expected = ('elseif bodySpeed >= MovePose.WALK_SPEED + 1 or '
                    '(runner.clip == "run" and bodySpeed >= MovePose.WALK_SPEED - 1) then "run"')
        self.assertIn(expected, tick)
        self.assertEqual("walk", clip_state(18.5, "walk"))
        self.assertEqual("run", clip_state(19.0, "walk"))
        self.assertEqual("run", clip_state(17.5, "run"))
        self.assertEqual("walk", clip_state(16.5, "run"))


if __name__ == "__main__":
    unittest.main()
