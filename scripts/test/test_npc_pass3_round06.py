"""NPC pass 3 round 06: walkers pause only for players on their level"""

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


class NpcPass3Round06(unittest.TestCase):
    def test_vertical_pause_gate(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("best < 4", code, path)
            self.assertIn("math.abs(nearest.Y - anchor.Y) <= 3.5", code, path)
            self.assertIn("flat < 4", code, path)
        spec = r"""
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = vec(0, 9.8, 0) } end
    return nil
  end } },
}
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
fireHeartbeat(0.1)
want(entry.pause == nil or entry.pause <= 0, "a player above must not pause the walker")
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = vec(3, 6, 0) } end
    return nil
  end } },
}
fireHeartbeat(0.1)
want(entry.pause ~= nil and entry.pause > 0, "a player beside the walker still pauses it")
print("PASS NPC PASS3 R6")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R6", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R6", out)


if __name__ == "__main__":
    unittest.main()
