"""Map audit pass 29 round 9: Clutter.groundTop builds a ray from non-finite x, z or fromY (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass29Round9(unittest.TestCase):
    def test_ground_top_finite_guard(self) -> None:
        for raw in pair("Clutter"):
            block = raw[raw.index("local function groundTop(x, z, fromY)"):raw.index("local function clusterOn(")]
            self.assertIn('type(x) ~= "number" or x ~= x or x == math.huge or x == -math.huge', block)
            self.assertIn('type(z) ~= "number" or z ~= z or z == math.huge or z == -math.huge', block)
            self.assertIn('type(fromY) ~= "number" or fromY ~= fromY or fromY == math.huge or fromY == -math.huge', block)
            self.assertLess(block.index("type(x) ~= \"number\""), block.index("workspace:Raycast"), block)

if __name__ == "__main__":
    unittest.main()
