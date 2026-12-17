"""World pass 1 round 19: FloorPatch.hasGround ray must respect collision and ignore water."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FloorPatch.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FloorPatch.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class FloorPatchGroundRayTest(unittest.TestCase):
    def test_has_ground_ray_uses_collision_filtered_params(self) -> None:
        src = read(BETA)
        self.assertIn("local rayParams = RaycastParams.new()", src)
        self.assertIn("rayParams.IgnoreWater = true", src)
        self.assertIn("rayParams.RespectCanCollide = true", src)
        self.assertIn(
            "workspace:Raycast(at + Vector3.new(0, 8, 0), Vector3.new(0, -(8 + reach), 0), rayParams)",
            src,
        )
        self.assertNotIn("workspace:Raycast(at + Vector3.new(0, 8, 0), Vector3.new(0, -(8 + reach), 0))\n\treturn hit ~= nil", src)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
