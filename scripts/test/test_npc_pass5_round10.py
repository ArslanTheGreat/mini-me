"""NPC pass 5 round 10: walk shoulders roll with the stride"""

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


class NpcPass5Round10(unittest.TestCase):

    def test_walk_shoulder_roll(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("math.rad(1.2) * swing", walk, path)
            self.assertIn("CFrame.Angles(swing * amp, 0, 0)", code, path)
            self.assertIn("CFrame.Angles(-swing * amp, 0, 0)", code, path)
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
local left = walker:FindFirstChild("Left Shoulder", true)
local right = walker:FindFirstChild("Right Shoulder", true)
want(math.abs(left.C0.RZ or 0) > 0.01, "left shoulder rolls, got " .. tostring(left.C0.RZ))
want((left.C0.RZ or 0) * (right.C0.RZ or 0) < 0, "shoulders roll opposite")
want(math.abs(left.C0.RX or 0) > 0.01, "arms still swing on X")
print("PASS NPC PASS5 R10")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R10", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R10", out)


if __name__ == "__main__":
    unittest.main()
