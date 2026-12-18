"""Map audit pass 26 round 12: GreatTreeRoute.buildStops reads raw stops and stop fields (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round12(unittest.TestCase):
    def test_build_stops_guard(self) -> None:
        for raw in pair("GreatTreeRoute"):
            block = raw[raw.index("local function buildStops()"):raw.index("function Route.start()")]
            self.assertIn('local stops = if type(TreeRoute.stops) == "table" then TreeRoute.stops else {}', block)
            self.assertIn('if type(s) == "table" and typeof(s.pos) == "Vector3"', block)
            self.assertIn("s.pos.X == s.pos.X and s.pos.Y == s.pos.Y and s.pos.Z == s.pos.Z", block)
            self.assertIn("math.abs(s.pos.X) ~= math.huge", block)
            self.assertNotIn("for _, s in ipairs(TreeRoute.stops) do", block)

if __name__ == "__main__":
    unittest.main()
