"""Foot IK on stairs, offline: the target for a fake stair, with no engine.

The maths is pure in `src/client/FootIK.luau` (`FootIK.plan`, `FootIK.targetFor`), so this file mirrors those two
functions in Python, reads the constants out of the Luau file so a change there breaks the test, and computes the
answer for each case: flat ground, a 1.00 rise, a 1.14 rise, a step down, ground out of reach, and flat ground with
zero writes.
"""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODULE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "FootIK.luau"


def constants() -> dict[str, float]:
    text = MODULE.read_text(encoding="utf-8")
    out = {}
    for name in ("RAY", "TOLERANCE", "STEP_UP", "STEP_DOWN", "SOLE", "FADE"):
        match = re.search(rf"FootIK\.{name} = (\d+\.?\d*)", text)
        assert match, f"{name} is not a plain number in the Luau file"
        out[name] = float(match.group(1))
    return out


C = constants()


def plan(rest_y: float, ground_y: float | None, sole: float | None = None) -> tuple[float | None, str | None]:
    """The same steps as FootIK.plan, in the same order."""
    s = C["SOLE"] if sole is None else sole
    if ground_y is None:
        return None, "no ground"
    delta = (ground_y + s) - rest_y
    if abs(delta) <= C["TOLERANCE"]:
        return None, "flat"
    if delta > C["STEP_UP"]:
        return None, "too high"
    if delta < -C["STEP_DOWN"]:
        return None, "too low"
    return delta, None


def target_for(foot: tuple[float, float, float], delta: float) -> tuple[float, float, float]:
    """Only the height moves, so the foot keeps its sideways place on the tread."""
    return (foot[0], foot[1] + delta, foot[2])


class StairTest(unittest.TestCase):
    def test_the_six_numbers_are_what_the_doc_says(self) -> None:
        self.assertEqual(6.0, C["RAY"])
        self.assertEqual(0.05, C["TOLERANCE"])
        self.assertEqual(1.20, C["STEP_UP"])
        self.assertEqual(0.80, C["STEP_DOWN"])
        self.assertEqual(0.15, C["SOLE"])
        self.assertEqual(0.12, C["FADE"])
        rises = re.search(r"FootIK\.STAIR_RISES = \{ ([\d\., ]+) \}", MODULE.read_text(encoding="utf-8"))
        self.assertIsNotNone(rises)
        self.assertEqual([1.0, 1.14], [float(n) for n in rises.group(1).split(",")])

    def test_a_flat_ground_rise_is_nothing(self) -> None:
        delta, why = plan(rest_y=3.15, ground_y=3.0)
        self.assertIsNone(delta)
        self.assertEqual("flat", why)

    def test_a_one_stud_rise_lands_the_sole_on_the_tread(self) -> None:
        delta, why = plan(rest_y=3.15, ground_y=4.0)
        self.assertIsNone(why)
        self.assertAlmostEqual(1.0, delta, places=6)
        self.assertEqual((1.0, 4.15, 2.0), target_for((1.0, 3.15, 2.0), delta))

    def test_the_114_rise_lands_too_and_the_step_up_has_room_over_it(self) -> None:
        delta, why = plan(rest_y=3.15, ground_y=4.14)
        self.assertIsNone(why)
        self.assertAlmostEqual(1.14, delta, places=6)
        self.assertLess(1.14, C["STEP_UP"], "the 1.14 rise must be inside the step up, not on the edge")

    def test_a_step_down_follows_the_ground_and_does_not_hang(self) -> None:
        delta, why = plan(rest_y=3.15, ground_y=2.4)
        self.assertIsNone(why)
        self.assertAlmostEqual(-0.60, delta, places=6)
        place = target_for((1.0, 3.15, 2.0), delta)
        self.assertEqual((1.0, 2.4 + C["SOLE"], 2.0), place, "the sole meets the lower ground, not the ankle")

    def test_ground_out_of_reach_leaves_the_foot_alone(self) -> None:
        self.assertEqual((None, "too high"), plan(rest_y=3.15, ground_y=5.0))
        self.assertEqual((None, "too low"), plan(rest_y=3.15, ground_y=1.0))
        self.assertEqual((None, "no ground"), plan(rest_y=3.15, ground_y=None))

    def test_flat_ground_writes_nothing_at_all(self) -> None:
        writes = 0
        for i in range(120):
            ground = 3.0 + (0.04 if i % 2 else -0.04)  # a slightly uneven but flat town
            delta, why = plan(rest_y=3.15, ground_y=ground)
            if delta is not None:
                writes += 1
        self.assertEqual(0, writes, "flat ground must write nothing")
        self.assertEqual((None, "flat"), plan(rest_y=3.15, ground_y=3.15 - C["SOLE"] + C["TOLERANCE"]))

    def test_the_ray_is_long_enough_for_the_two_rises(self) -> None:
        # the ray starts at the hip and goes through the foot; the foot must reach the tread of both rises
        hip_height = 3.0
        self.assertGreater(C["RAY"], C["STEP_UP"] + hip_height * 0.5, "the ray must pass the foot on a step")
        for rise in (1.0, 1.14):
            self.assertLessEqual(rise, C["STEP_UP"], f"the {rise} rise is above the step up")
            delta, why = plan(rest_y=3.15, ground_y=3.0 + rise)
            self.assertAlmostEqual(rise, delta, places=6, msg=why or "")


if __name__ == "__main__":
    unittest.main()
