"""NPC pass 3 round 08: waypoint arrival radius stops corner cutting"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass3Round08(unittest.TestCase):
    def test_waypoint_radius(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local WAYPOINT_RADIUS = 2.5", code, path)
            self.assertIn("if gap < WAYPOINT_RADIUS then", code, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
walker:PivotTo(CFrame.new(7, 3, 0))
fireHeartbeat(0.1)
want(entry.index == 2, "3 studs from waypoint must not cut the corner, got index " .. tostring(entry.index))
walker:PivotTo(CFrame.new(8, 3, 0))
fireHeartbeat(0.1)
want(entry.index == 1, "2 studs from waypoint must advance, got index " .. tostring(entry.index))
print("PASS NPC PASS3 R8")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R8", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R8", out)


if __name__ == "__main__":
    unittest.main()
