"""R6 rebuild audit round 9: FootIK samples straight down under the foot on slopes and stairs.

Source checks plus Python geometry only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
FOOT = SRC / "client" / "FootIK.luau"


class R6Round9Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.foot = FOOT.read_text(encoding="utf-8")
        self.step = self.foot[self.foot.index("function FootIK.step(state, leg, dt: number): boolean"):
                              self.foot.index("function FootIK.start(character)")]

    def test_ray_is_vertical_under_the_foot_not_angled_through_it(self) -> None:
        self.assertIn("local origin = Vector3.new(to.X, from.Y, to.Z)", self.step)
        self.assertIn("local dir = Vector3.new(0, -1, 0)", self.step)
        self.assertIn("workspace:Raycast(origin, dir * length, params)", self.step)
        self.assertNotIn("local dir = to - from", self.step)
        self.assertNotIn("dir = dir.Unit", self.step)
        self.assertNotIn("workspace:Raycast(from, dir * length", self.step)

    def test_slope_and_stair_hit_point_stays_under_the_foot(self) -> None:
        # R6 rest positions: root at y 3, leg centre 2 below the root and 0.5 to each side.
        root = (0.0, 3.0, 0.0)
        foot = (0.5, 1.0, 0.0)
        ray_length = 6.0

        def hit_slope(origin: tuple[float, float, float], direction: tuple[float, float, float]) -> tuple[float, float]:
            # Slope through the ground point under the foot: y = -0.5 * (x - foot.x).
            t = (-0.5 * (origin[0] - foot[0]) - origin[1]) / (direction[1] + 0.5 * direction[0])
            return origin[0] + t * direction[0], origin[1] + t * direction[1]

        # Old ray: from the hip through the foot and beyond, length 6.
        dx, dy, dz = foot[0] - root[0], foot[1] - root[1], foot[2] - root[2]
        mag = (dx * dx + dy * dy + dz * dz) ** 0.5
        old = (dx / mag, dy / mag, dz / mag)
        old_x, old_y = hit_slope(root, old)
        new_x, new_y = hit_slope((foot[0], root[1], foot[2]), (0.0, -1.0, 0.0))
        self.assertAlmostEqual(foot[0], new_x, places=6, msg="vertical ray hits directly under the foot")
        self.assertAlmostEqual(0.0, new_y, places=6)
        self.assertGreater(abs(old_x - foot[0]), 0.25, "the old angled ray drifts off the foot's X")
        self.assertGreater(abs(old_y - new_y), 0.05, "the old ray can move the lift by more than the flat tolerance")

        # Stair tread at y = 1 under the foot (root 3 studs above it, foot centre 1 above it):
        # the old angled ray reaches the tread 0.25 studs ahead of the foot, not under it.
        stair_root = (root[0], root[1] + 1.0, root[2])
        stair_foot = (foot[0], foot[1] + 1.0, foot[2])
        dx2, dy2, dz2 = stair_foot[0] - stair_root[0], stair_foot[1] - stair_root[1], stair_foot[2] - stair_root[2]
        mag2 = (dx2 * dx2 + dy2 * dy2 + dz2 * dz2) ** 0.5
        old2 = (dx2 / mag2, dy2 / mag2, dz2 / mag2)
        t_old = (1.0 - stair_root[1]) / old2[1]
        old_tread_x = stair_root[0] + t_old * old2[0]
        self.assertAlmostEqual(stair_foot[0] + 0.25, old_tread_x, places=6)
        self.assertGreater(abs(old_tread_x - stair_foot[0]), 0.1, "on a stair the old ray sampled another tread point")

    def test_footik_keeps_r6_only_and_never_writes_joint_c0(self) -> None:
        code = "\n".join(line.split("--")[0] for line in self.foot.splitlines())
        for gone in ("LeftUpperLeg", "RightUpperLeg", "LeftLowerLeg", "RightLowerLeg", "LeftFoot", "RightFoot"):
            self.assertNotIn(gone, code)
        for gone in ("joint.C0", "joint.C1", "Transform ="):
            self.assertNotIn(gone, code)
        self.assertIn("local length = FootIK.RAY", self.step)
        self.assertIn('if humanoid.RigType ~= Enum.HumanoidRigType.R6 then', self.foot)
        self.assertIn("state.humanoid.Health <= 0", self.foot)


if __name__ == "__main__":
    unittest.main()
