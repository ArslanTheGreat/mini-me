"""World pass 1 round 20: RusticLook.groundAt ray must respect collision."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class RusticLookGroundRayTest(unittest.TestCase):
    def test_ground_ray_uses_respect_can_collide(self) -> None:
        src = read(BETA)
        start = src.index("local rayParams = RaycastParams.new()")
        end = src.index("-- Is this box clear", start)
        block = src[start:end]
        self.assertIn("rayParams.IgnoreWater = true", block)
        self.assertIn("rayParams.RespectCanCollide = true", block)
        self.assertIn("local result = workspace:Raycast(from, Vector3.new(0, -400, 0), rayParams)", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
