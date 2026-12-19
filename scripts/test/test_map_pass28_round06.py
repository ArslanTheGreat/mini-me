"""Map audit pass 28 round 6: TravelDoors.groundAt casts with non-finite x/z/fallback (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass28Round6(unittest.TestCase):
    def test_ground_at_finite_guards(self) -> None:
        for raw in pair("TravelDoors"):
            block = raw[raw.index("local function floorAt"):raw.index("local function piece(")]
            self.assertIn('local safeFallback = if type(fallback) == "number" and fallback == fallback and math.abs(fallback) ~= math.huge then fallback else 0', block)
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" or x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then', block)
            self.assertIn('if typeof(ignore) ~= "Instance" then', block)
            self.assertIn("return floorAt(x, z, safeFallback, ignore) or safeFallback", block)
            self.assertIn("Vector3.new(x, safeFallback + 40, z)", block)
            self.assertNotIn("Vector3.new(x, fallback + 40, z)", block)


if __name__ == "__main__":
    unittest.main()
