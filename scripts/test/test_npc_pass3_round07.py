"""NPC pass 3 round 07: walk stride grows with speed"""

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


class NpcPass3Round07(unittest.TestCase):
    def test_stride_scales_with_speed(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("math.clamp(0.42 + speed * 0.045, 0.42, 0.75)", code, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
local root = walker:FindFirstChild("HumanoidRootPart")
local hip = walker:FindFirstChild("Left Hip", true)
root.AssemblyLinearVelocity = { Magnitude = 2 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local slow = math.abs(hip.C0.RX or 0)
root.AssemblyLinearVelocity = { Magnitude = 8 }
entry.walkPhase = math.pi / 2
fireHeartbeat(0)
local fast = math.abs(hip.C0.RX or 0)
want(slow > 0.35, "slow stride amplitude, got " .. tostring(slow))
want(fast > slow + 0.1, "fast stride must exceed slow, slow " .. tostring(slow) .. " fast " .. tostring(fast))
print("PASS NPC PASS3 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R7", out)


if __name__ == "__main__":
    unittest.main()
