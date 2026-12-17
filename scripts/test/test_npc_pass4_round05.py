"""NPC pass 4 round 05: walk head bob"""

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


class NpcPass4Round05(unittest.TestCase):
    def test_walk_head_bob(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("math.rad(2.2) * math.abs(swing)", walk, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
local root = walker:FindFirstChild("HumanoidRootPart")
root.AssemblyLinearVelocity = { Magnitude = 6 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local neck = walker:FindFirstChild("Neck", true)
want(neck.C0.RX ~= nil and math.abs(neck.C0.RX) > 0.01, "walk head bobs, got RX " .. tostring(neck.C0.RX))
entry.walkPhase = 0
fireHeartbeat(0)
want(math.abs(neck.C0.RX or 0) < 0.005, "walk head levels at the passing pose")
print("PASS NPC PASS4 R5")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R5", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R5", out)


if __name__ == "__main__":
    unittest.main()
