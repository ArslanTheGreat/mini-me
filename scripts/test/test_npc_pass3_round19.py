"""NPC pass 3 round 19: walkers turn collision off so they cannot block paths"""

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


class NpcPass3Round19(unittest.TestCase):
    def test_walker_parts_non_colliding(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("d.CanCollide = false", walk, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local torso = walker:FindFirstChild("Torso")
torso.CanCollide = true
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
want(torso.CanCollide == false, "walker body must not collide with players")
print("PASS NPC PASS3 R19")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R19", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R19", out)


if __name__ == "__main__":
    unittest.main()
