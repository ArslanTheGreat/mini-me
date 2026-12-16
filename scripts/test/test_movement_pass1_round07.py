"""Movement audit pass 1 round 7: proof camera rays only hit collidable surfaces.

Test only; no Studio Play claim.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PHOTO = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class MovementPass1Round07Test(unittest.TestCase):
    def test_floor_head_and_sight_rays_respect_collision(self) -> None:
        code = strip_comments(PHOTO.read_text(encoding="utf-8"))
        floor = code[code.index("local function floorUnder"):code.index("local function releaseCamera")]
        self.assertIn("local params = RaycastParams.new()", floor)
        self.assertIn("params.RespectCanCollide = true", floor)
        self.assertIn("workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -400, 0), params)", floor)
        shoot = code[code.index("local function shoot("):code.index("_G.HG_CAM_RELEASE")]
        self.assertIn("local params = RaycastParams.new()", shoot)
        self.assertIn("params.RespectCanCollide = true", shoot)
        self.assertIn("workspace:Raycast(camPos, Vector3.new(0, 0.8, 0), params)", shoot)
        self.assertIn("workspace:Raycast(camPos, toTarget.Unit * (dist - 0.5), params)", shoot)


if __name__ == "__main__":
    unittest.main()
