"""NPC pass 6 round 07: shoulder roll scales with speed"""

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


class NpcPass6Round07(unittest.TestCase):

    def test_shoulder_speed(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("math.rad(1.2) * swing", walk, path)
            self.assertIn("math.clamp(0.7 + speed * 0.07, 0.7, 1.2)", walk, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
local root = walker:FindFirstChild("HumanoidRootPart")
local shoulder = walker:FindFirstChild("Left Shoulder", true)
root.AssemblyLinearVelocity = { Magnitude = 2 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local slow = math.abs(shoulder.C0.RZ or 0)
root.AssemblyLinearVelocity = { Magnitude = 8 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local fast = math.abs(shoulder.C0.RZ or 0)
want(slow > 0.005, "slow shoulder roll has motion, got " .. tostring(slow))
want(fast > slow + 0.003, "faster stride rolls shoulders more, slow " .. tostring(slow) .. " fast " .. tostring(fast))
print("PASS NPC PASS6 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R7", out)


if __name__ == "__main__":
    unittest.main()
