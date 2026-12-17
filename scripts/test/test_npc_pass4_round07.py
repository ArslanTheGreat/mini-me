"""NPC pass 4 round 07: waypoint rest pause"""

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


class NpcPass4Round07(unittest.TestCase):
    def test_waypoint_rest(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("entry.rest = 0.35", code, path)
            self.assertIn("if (entry.rest or 0) > 0 then", code, path)
            self.assertIn("entry.rest = nil", code, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
walker:PivotTo(CFrame.new(8, 3, 0))
fireHeartbeat(0.1)
want(entry.rest ~= nil and entry.rest > 0, "reaching a waypoint sets a rest")
want(entry.index == 1, "waypoint advances")
table.clear(MOVES)
fireHeartbeat(0.4)
want(entry.rest == nil, "rest ends")
local last = MOVES[#MOVES]
want(last ~= nil and math.abs(last.X - 0) < 0.5, "rest end moves to the next waypoint, got " .. tostring(last and last.X))
print("PASS NPC PASS4 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R7", out)


if __name__ == "__main__":
    unittest.main()
