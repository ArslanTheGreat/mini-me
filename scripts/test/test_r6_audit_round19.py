"""R6 rebuild audit round 19: the published heading eases on sharp direction changes.

Source checks plus Python simulation of the heading blend. No Studio or Play run exists here.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
RUNNER = SRC / "client" / "MovePoseRunner.luau"


def shortest(start: float, target: float) -> float:
    return (target - start + 180) % 360 - 180


def alpha(dt: float, seconds: float) -> float:
    return 1 - 0.1 ** (dt / seconds)


def direction_for(angle: float) -> str:
    import math
    order = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
    index = math.floor(angle / 45 + 0.5) % 8
    return order[index]


def step(previous: float | None, angle: float, moving: bool, dt: float = 1 / 60) -> tuple[float, str, float]:
    a = alpha(dt, 0.12)
    if moving and previous is not None:
        raw = previous + shortest(previous, angle) * a
    else:
        raw = angle if moving else 0
    signed = (raw + 180) % 360 - 180
    return signed, direction_for(signed), abs(signed)


class R6Round19Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.code = RUNNER.read_text(encoding="utf-8")

    def test_turn_publishes_the_blended_heading_not_the_raw_angle(self) -> None:
        turn = self.code[self.code.index("function MovePoseRunner.turn(runner, moveX, moveZ, dt)"):
                         self.code.index("-- PASS 306: THE BACKWARD WALK")]
        self.assertIn("local alpha = MovePose.alpha(dt, 0.12)", turn)
        self.assertIn("runner.headingSigned = (headingSigned + 180) % 360 - 180", turn)
        self.assertIn("runner.heading = MoveClip.directionFor(runner.headingSigned)", turn)
        self.assertIn("runner.headingAngle = math.abs(runner.headingSigned)", turn)
        self.assertIn("MovePose.shortest(fromAngle, angle) * alpha", turn)
        self.assertNotIn("runner.headingAngle = math.abs(angle)", turn,
                         "the published heading angle must come from the eased heading")
        self.assertIn('SetAttribute("HG_Heading", runner.heading or "forward")', self.code)
        self.assertIn('SetAttribute("HG_HeadingAngle", math.floor((runner.headingAngle or 0) * 10 + 0.5) / 10)', self.code)
        # The blend stays inside the turn function so guarded baseline line pins do not move.
        self.assertGreaterEqual(turn.count("headingSigned"), 4)

    def test_a_sharp_reversal_blends_instead_of_snapping_to_back(self) -> None:
        signed = None
        signed, first_name, _ = step(signed, 0.0, True)
        self.assertEqual("forward", first_name)
        names = []
        for _ in range(80):
            signed, name, angle = step(signed, 180.0, True)
            names.append(name)
        self.assertNotEqual("back", names[0], "a 180 degree change must not snap to back on frame one")
        self.assertGreater(names.count("back"), 0, "the blend must finish on back")
        self.assertGreater(names.index("back"), 0)
        self.assertLess(names.index("back"), 20, "the 0.12 s blend must settle quickly")
        self.assertEqual("back", names[-1])
        self.assertAlmostEqual(180.0, abs(signed), places=3)

    def test_the_blend_takes_the_short_way_across_the_wrap(self) -> None:
        signed = 170.0
        before = signed
        signed, name, angle = step(signed, -170.0, True)
        self.assertLessEqual(abs(shortest(before, signed)), 10.0,
                             "170 to -170 is 20 degrees, not a 340 degree spin")
        for _ in range(60):
            signed, name, angle = step(signed, -170.0, True)
        self.assertAlmostEqual(-170.0, signed, places=3)
        self.assertEqual("back", direction_for(signed))
        # Stopping resets the blend to forward, as the raw heading did before.
        signed, name, angle = step(signed, 0.0, False)
        self.assertEqual(0.0, signed)
        self.assertEqual("forward", name)
        self.assertEqual(0.0, angle)


if __name__ == "__main__":
    unittest.main()
