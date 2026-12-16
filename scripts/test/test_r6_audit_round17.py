"""R6 rebuild audit round 17: FootIK samples a stair tread above a lowered stance root.

Source checks plus Python ray geometry only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
FOOT = SRC / "client" / "FootIK.luau"


class R6Round17Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.foot = FOOT.read_text(encoding="utf-8")
        self.step = self.foot[self.foot.index("function FootIK.step(state, leg, dt: number): boolean"):
                              self.foot.index("-- Turn foot planting on for one character.")]
        self.step_up = float(re.search(r"FootIK\.STEP_UP = ([\d.]+)", self.foot).group(1))
        self.ray = float(re.search(r"FootIK\.RAY = ([\d.]+)", self.foot).group(1))
        self.tolerance = float(re.search(r"FootIK\.TOLERANCE = ([\d.]+)", self.foot).group(1))

    def test_ray_start_is_lifted_one_step_up_when_the_root_is_lower(self) -> None:
        self.assertIn("if to.Y + FootIK.STEP_UP > from.Y then", self.step)
        self.assertIn("from = Vector3.new(from.X, to.Y + FootIK.STEP_UP, from.Z)", self.step)
        self.assertIn("local origin = Vector3.new(to.X, from.Y, to.Z)", self.step)
        self.assertIn("local dir = Vector3.new(0, -1, 0)", self.step)
        self.assertIn("workspace:Raycast(origin, dir * length, params)", self.step)
        self.assertLess(self.step.index("if to.Y + FootIK.STEP_UP > from.Y then"),
                        self.step.index("local origin = Vector3.new(to.X, from.Y, to.Z)"))

    def test_prone_root_below_a_stair_tread_still_samples_the_tread(self) -> None:
        # Floor 0, R6 leg centre 1.0 with measured sole 1.0, next tread top 1.14.
        # R6 stance root lowers to about 0.7 in prone, below the next tread.
        foot_y = 1.0
        sole = 1.0
        tread = 1.14
        prone_root_y = 0.7
        old_origin_y = prone_root_y
        new_origin_y = max(prone_root_y, foot_y + self.step_up)

        def ground_under(origin_y: float) -> float:
            # The ray only sees a horizontal top surface when it starts at or above that top.
            if origin_y >= tread and origin_y - tread <= self.ray:
                return tread
            if origin_y >= 0.0 and origin_y <= self.ray:
                return 0.0
            return None

        old_ground = ground_under(old_origin_y)
        new_ground = ground_under(new_origin_y)
        self.assertEqual(0.0, old_ground, "the old low ray misses the tread above the prone root")
        self.assertEqual(tread, new_ground, "the lifted ray starts above the tread it must sample")

        def plan(ground: float | None) -> float | None:
            if ground is None:
                return None
            delta = (ground + sole) - foot_y
            if abs(delta) <= self.tolerance or delta > self.step_up or delta < -0.80:
                return None
            return delta

        self.assertIsNone(plan(old_ground), "the old ray reports flat floor instead of the stair rise")
        delta = plan(new_ground)
        self.assertAlmostEqual(1.14, delta, places=6)
        self.assertIsNotNone(delta)
        self.assertLess(delta, self.step_up)
        target_y = foot_y + delta
        self.assertAlmostEqual(tread + sole, target_y, places=6)

    def test_standing_root_floor_is_not_moved_and_ray_reaches_the_floor(self) -> None:
        # Three studs above the floor and a long ray: the root is already above foot + one step up.
        root_y = 3.0
        foot_y = 1.0
        self.assertEqual(root_y, max(root_y, foot_y + self.step_up))
        self.assertEqual(6.0, self.ray)
        self.assertGreaterEqual(self.ray, self.step_up + 2.0)
        code = "\n".join(line.split("--")[0] for line in self.foot.splitlines())
        for gone in ("joint.C0", "joint.C1", "Transform =", "LeftUpperLeg", "RightUpperLeg"):
            self.assertNotIn(gone, code)


if __name__ == "__main__":
    unittest.main()
