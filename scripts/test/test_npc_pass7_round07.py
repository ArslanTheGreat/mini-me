"""NPC pass 7 round 07: walker nudge count resets after moving"""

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


class NpcPass7Round07(unittest.TestCase):

    def test_nudge_reset(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("entry.stuckFor = 0\n\t\t\t\t\t\tentry.nudges = 0", code, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
local root = walker:FindFirstChild("HumanoidRootPart")
for _ = 1, 9 do fireHeartbeat(0.1) end
want(entry.nudges == 1, "one stalled nudge recorded, got " .. tostring(entry.nudges))
root.AssemblyLinearVelocity = { Magnitude = 5 }
fireHeartbeat(0.1)
want(entry.nudges == nil or entry.nudges == 0, "moving walker clears old nudges, got " .. tostring(entry.nudges))
print("PASS NPC PASS7 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R7", out)


if __name__ == "__main__":
    unittest.main()
