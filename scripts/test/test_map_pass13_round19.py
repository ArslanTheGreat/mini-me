"""Pass 13 round 19: PhotoHelper.shoot accepts a NaN or infinite distance, height or angle, which builds a NaN camera CFrame."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/PhotoHelper.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round19(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.shoot = raw[raw.index("local function shoot("):raw.index("_G.HG_CAM_RELEASE = releaseCamera")]

    def test_distance_and_height_are_finite_checked(self) -> None:
        self.assertIn("distanceN ~= distanceN", self.shoot)
        self.assertIn("distanceN == math.huge", self.shoot)
        self.assertIn("distanceN <= 0", self.shoot)
        self.assertIn("heightN ~= heightN", self.shoot)
        self.assertIn("heightN == -math.huge", self.shoot)
        self.assertLess(self.shoot.index("distanceN ~= distanceN"), self.shoot.index("local camXZ"))

    def test_angle_is_finite_checked_and_defaults_kept(self) -> None:
        self.assertIn("angleN ~= angleN", self.shoot)
        self.assertIn("distanceN = 20", self.shoot)
        self.assertIn("heightN = 1.6", self.shoot)
        self.assertIn("angleN = 0", self.shoot)
        self.assertNotIn("distance = tonumber(distance) or 20", self.shoot)

    def test_shoot_sanitize_simulation(self) -> None:
        self.assertIn("distanceN = 20", self.shoot)
        def nums(distance, height, angle):
            d = 20 if distance is None or distance != distance or distance in (float("inf"), float("-inf")) or distance <= 0 else distance
            h = 1.6 if height is None or height != height or height in (float("inf"), float("-inf")) else height
            a = 0 if angle is None or angle != angle or angle in (float("inf"), float("-inf")) else angle
            return d, h, a
        self.assertEqual((20, 1.6, 0), nums(float("nan"), float("inf"), float("-inf")))
        self.assertEqual((10, 2.0, 45), nums(10, 2.0, 45))


if __name__ == "__main__":
    unittest.main()
