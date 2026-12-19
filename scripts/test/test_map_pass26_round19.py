"""Map audit pass 26 round 19: VaultDress floor check ray hits decorative non-colliding parts (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round19(unittest.TestCase):
    def test_vault_dress_floor_ray_params(self) -> None:
        for raw in pair("VaultDress"):
            self.assertIn("local floorParams = RaycastParams.new()", raw)
            self.assertIn("floorParams.RespectCanCollide = true", raw)
            self.assertIn("floorParams.IgnoreWater = true", raw)
            self.assertIn("floorParams.FilterDescendantsInstances = { folder }", raw)
            self.assertIn("workspace:Raycast(Vector3.new(cx, floorY + 6, cz), Vector3.new(0, -30, 0), floorParams)", raw)

if __name__ == "__main__":
    unittest.main()
