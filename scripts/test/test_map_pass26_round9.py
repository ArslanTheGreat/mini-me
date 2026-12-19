"""Map audit pass 26 round 9: MineMap floor rays ignore CanCollide and water (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round9(unittest.TestCase):
    def test_floormap_ray_params(self) -> None:
        for raw in pair("MineMap"):
            self.assertIn("local FLOOR_RAY = RaycastParams.new()", raw)
            self.assertIn("FLOOR_RAY.RespectCanCollide = true", raw)
            self.assertIn("FLOOR_RAY.IgnoreWater = true", raw)
            self.assertIn("workspace:Raycast(Vector3.new(x, fromY, z), Vector3.new(0, -(fromY + 200), 0), FLOOR_RAY)", raw)

if __name__ == "__main__":
    unittest.main()
