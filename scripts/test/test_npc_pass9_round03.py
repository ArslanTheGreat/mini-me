"""NPC pass 9 round 03: walkLoop snapshots its waypoint list."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass9Round03(unittest.TestCase):

    def test_waypoints_copied(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            loop = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("local path = {}", loop, path)
            self.assertIn("Vector3.new(wp.X, wp.Y, wp.Z)", loop, path)
            self.assertIn("waypoints = path", loop, path)
            self.assertNotIn("waypoints = waypoints", loop, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local pts = { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }
local entry = People.walkLoop(walker, pts, 4.5)
want(entry ~= nil, "walker starts")
pts[1] = Vector3.new(500, 3, 500)
pts[2] = Vector3.new(510, 3, 500)
want(entry.waypoints[1].X == 0 and entry.waypoints[2].X == 10,
  "walker keeps its own copy of the path")
print("PASS NPC PASS9 R3")
"""
        if H.luau_binary():
            code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec,
                                   "PASS NPC PASS9 R3", "return People")
            self.assertEqual(0, code, out)
            self.assertIn("PASS NPC PASS9 R3", out)


if __name__ == "__main__":
    unittest.main()
