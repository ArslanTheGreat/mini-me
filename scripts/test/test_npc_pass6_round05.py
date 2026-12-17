"""NPC pass 6 round 05: paused walker stops bob and roll"""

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


class NpcPass6Round05(unittest.TestCase):

    def test_paused_stride_still(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("local stride = if moving then 1 else 0", walk, path)
            self.assertIn("math.rad(2.2) * math.abs(swing)", walk, path)
            self.assertIn("math.rad(1.2) * swing", walk, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
local root = walker:FindFirstChild("HumanoidRootPart")
root.AssemblyLinearVelocity = { Magnitude = 0.2 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local hip = walker:FindFirstChild("Left Hip", true)
local shoulder = walker:FindFirstChild("Left Shoulder", true)
local neck = walker:FindFirstChild("Neck", true)
want(math.abs(hip.C0.RX or 0) < 0.001, "paused legs stop swinging, got " .. tostring(hip.C0.RX))
want(math.abs(shoulder.C0.RZ or 0) < 0.001, "paused shoulders stop rolling, got " .. tostring(shoulder.C0.RZ))
want(math.abs(neck.C0.RX or 0) < 0.001, "paused head stops bobbing, got " .. tostring(neck.C0.RX))
root.AssemblyLinearVelocity = { Magnitude = 6 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
want(math.abs(neck.C0.RX or 0) > 0.01, "moving walker still bobs")
print("PASS NPC PASS6 R5")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R5", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R5", out)


if __name__ == "__main__":
    unittest.main()
