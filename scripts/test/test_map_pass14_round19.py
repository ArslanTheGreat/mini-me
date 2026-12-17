"""Pass 14 round 19: PhotoHelper.shoot always casts the sight ray with toTarget.Unit and dist minus 0.5, so a target at the camera gives a zero unit vector and a negative ray."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "client/PhotoHelper.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.shoot = self.raw[self.raw.index("local function shoot("):self.raw.index("\n_G.HG_CAM_RELEASE = releaseCamera", self.raw.index("local function shoot("))]
    def test_sight_ray_guarded_by_distance(self) -> None:
        self.assertIn("local ray = if dist > 0.5 then workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5), params) else nil", self.shoot)
        self.assertNotIn("local ray = workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5), params)", self.shoot)

    def test_too_close_sight_label(self) -> None:
        self.assertIn('"too close to sight"', self.shoot)
        self.assertIn("if dist <= 0.5 then", self.shoot)

    def test_sight_simulation(self) -> None:
        self.assertIn('"too close to sight"', self.shoot)
        def sight(dist, blocked):
            ray = ("blocked by " + blocked) if blocked else None
            if dist <= 0.5:
                return "too close to sight", None
            return (ray if ray else "clear sight"), (0 if ray else None)
        label, ray = sight(0.0, "Rock")
        self.assertEqual("too close to sight", label)
        self.assertIsNone(ray)
        self.assertEqual("blocked by Rock", sight(5.0, "Rock")[0])

if __name__ == "__main__":
    unittest.main()
