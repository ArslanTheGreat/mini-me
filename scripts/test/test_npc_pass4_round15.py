"""NPC pass 4 round 15: walkers blink while walking"""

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


class NpcPass4Round15(unittest.TestCase):
    def test_walk_blink(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            walk = code[code.index("function People.walkLoop"):code.index("local function animateIdle")]
            self.assertIn("eyes = eyesOf(model)", walk, path)
            anim = code[code.index("local function animateWalk"):code.index("local function turnBody")]
            self.assertIn("blinkEyes(entry)", anim, path)
        spec = r"""
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk", face = "narrow",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
want(entry ~= nil, "walker starts")
local eye = nil
for _, d in ipairs(walker:GetDescendants()) do
  if d.Name == "EyeLeft" then eye = d end
end
want(eye ~= nil, "eye frame exists")
entry.phase = 0
entry.clock = 4.06
fireHeartbeat(0)
want(eye.Size.Y < 0.05, "walker eyes close during blink, got " .. tostring(eye.Size.Y))
entry.clock = 1
fireHeartbeat(0)
want(eye.Size.Y > 0.08, "walker eyes reopen after blink, got " .. tostring(eye.Size.Y))
print("PASS NPC PASS4 R15")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R15", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R15", out)


if __name__ == "__main__":
    unittest.main()
