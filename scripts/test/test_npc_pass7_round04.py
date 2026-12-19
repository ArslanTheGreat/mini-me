"""NPC pass 7 round 04: attentive stander breathing calms"""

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


class NpcPass7Round04(unittest.TestCase):

    def test_attentive_breath(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local attentive = nearest and best < 12", idle, path)
            self.assertIn("* (if attentive then 0.45 else 1)", idle, path)
            self.assertIn("(entry.breathScale or 1)", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local model = People.build({ id = "queue_one", name = "Ida", role = "queue",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), lines = { "Morning." } })
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local root = model:FindFirstChild("HumanoidRootPart")
local shoulder = model:FindFirstChild("Left Shoulder", true)
entry.phase = 0
entry.clock = 1
fireHeartbeat(0)
local far = math.abs(shoulder.C0.RZ or 0)
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = root.Position + vec(2, 0, 0) } end
    return nil
  end } },
}
entry.phase = 0
entry.clock = 1
fireHeartbeat(0)
local near = math.abs(shoulder.C0.RZ or 0)
want(far > 0.01, "idle breathing moves far from a player, got " .. tostring(far))
want(near < far * 0.6, "breathing calms near a player, far " .. tostring(far) .. " near " .. tostring(near))
print("PASS NPC PASS7 R4")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R4", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R4", out)


if __name__ == "__main__":
    unittest.main()
