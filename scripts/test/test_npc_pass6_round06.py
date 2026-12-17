"""NPC pass 6 round 06: walk root C0 roll"""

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


class NpcPass6Round06(unittest.TestCase):

    def test_walk_root_roll(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("if rig.root then", walk, path)
            self.assertIn("math.rad(0.5) * swing * stride", walk, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
local root = walker:FindFirstChild("HumanoidRootPart")
root.AssemblyLinearVelocity = { Magnitude = 6 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local rootJoint = walker:FindFirstChild("RootJoint", true)
want(rootJoint.C0.RZ ~= nil and math.abs(rootJoint.C0.RZ) > 0.004,
  "walk root rolls on C0, got RZ " .. tostring(rootJoint.C0.RZ))
want(rootJoint.Transform == BASE_CF, "root Transform must stay untouched")
entry.walkPhase = 0
fireHeartbeat(0)
want(math.abs(rootJoint.C0.RZ or 0) < 0.001, "root roll returns at passing pose")
print("PASS NPC PASS6 R6")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R6", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R6", out)


if __name__ == "__main__":
    unittest.main()
