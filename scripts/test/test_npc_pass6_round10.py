"""NPC pass 6 round 10: walker stuck timer uses dt"""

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


class NpcPass6Round10(unittest.TestCase):

    def test_stuck_dt(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("entry.stuckFor = (entry.stuckFor or 0) + dt", code, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
fireHeartbeat(0.5)
want(entry.nudges == nil, "no nudge before the stuck window, got " .. tostring(entry.nudges))
fireHeartbeat(0.5)
want(entry.nudges == 1, "stuck window uses dt and nudges once, got " .. tostring(entry.nudges))
print("PASS NPC PASS6 R10")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R10", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R10", out)


if __name__ == "__main__":
    unittest.main()
