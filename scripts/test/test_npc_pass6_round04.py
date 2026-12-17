"""NPC pass 6 round 04: idle breathing scale by role"""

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


class NpcPass6Round04(unittest.TestCase):

    def test_breath_role(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            stand = code[code.index("function People.stand"):code.index("local function waypointOk")]
            self.assertIn("breathScale = breathScale", stand, path)
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local breath = math.sin", idle, path)
            self.assertIn("(entry.breathScale or 1)", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local function make(id, role)
  local model = People.build({ id = id, name = id, role = role,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
  model.Parent = { _children = {} }
  local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
  entry.phase = 0
  entry.clock = 1
  return model, entry
end
local sit = make("sit", "sit")
local walk = make("walk", "walk")
fireHeartbeat(0)
local sh = sit:FindFirstChild("Left Shoulder", true)
local wh = walk:FindFirstChild("Left Shoulder", true)
local s = math.abs(sh.C0.RZ or 0)
local w = math.abs(wh.C0.RZ or 0)
want(w > s + 0.005, "walker breathes deeper than sitter, sitter " .. tostring(s) .. " walker " .. tostring(w))
print("PASS NPC PASS6 R4")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R4", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R4", out)


if __name__ == "__main__":
    unittest.main()
