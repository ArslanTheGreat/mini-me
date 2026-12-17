"""NPC pass 4 round 04: ambient idle look around"""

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


class NpcPass4Round04(unittest.TestCase):
    def test_ambient_idle_look(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("* 0.35", idle, path)
            self.assertIn("* 0.28", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local model = People.build({ id = "sitter", name = "Ottilie", role = "sit",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(64, 72, 90), lines = { "Morning." } })
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
entry.phase = 0
entry.clock = 1.5
fireHeartbeat(0.2)
local neck = model:FindFirstChild("Neck", true)
want(neck.C0.RY ~= nil and math.abs(neck.C0.RY) > 0.05, "idle looks around with no player, got " .. tostring(neck.C0.RY))
print("PASS NPC PASS4 R4")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R4", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R4", out)


if __name__ == "__main__":
    unittest.main()
