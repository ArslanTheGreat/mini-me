"""Map audit pass 29 round 15: FloorPatch.hasGround rays from a non-Vector3 point or bad reach (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round15(unittest.TestCase):
    def test_has_ground_point_and_reach_guard(self) -> None:
        for raw in pair("FloorPatch"):
            block = raw[raw.index("local function hasGround(at: Vector3, reach: number, ignore): boolean"):raw.index("local function patch(")]
            self.assertIn('if typeof(at) ~= "Vector3" or type(reach) ~= "number" or reach ~= reach or reach == math.huge or reach == -math.huge or reach < 0 then', block)
            self.assertIn("return false", block)

if __name__ == "__main__":
    unittest.main()
