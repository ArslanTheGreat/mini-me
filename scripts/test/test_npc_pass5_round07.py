"""NPC pass 5 round 07: idle sway goes still near a player"""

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


class NpcPass5Round07(unittest.TestCase):

    def test_idle_attentive_still(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local attentive = nearest and best < 12", idle, path)
            self.assertIn("if attentive then", idle, path)
            self.assertIn("local sway = math.sin", idle, path)
            self.assertIn("math.rad(1.4) * sway", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local model = People.build({ id = "queue_one", name = "Ida", role = "queue",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), lines = { "Morning." } })
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local root = model:FindFirstChild("HumanoidRootPart")
local leftHip = model:FindFirstChild("Left Hip", true)
entry.phase = 0
entry.clock = 1
fireHeartbeat(0)
want(math.abs(leftHip.C0.RZ or 0) > 0.01, "idle still sways with nobody near, got " .. tostring(leftHip.C0.RZ))
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = root.Position + vec(2, 0, 0) } end
    return nil
  end } },
}
entry.phase = 0
entry.clock = 1
fireHeartbeat(0)
want(math.abs(leftHip.C0.RZ or 0) < 0.001, "sway stops near a watching player, got " .. tostring(leftHip.C0.RZ))
print("PASS NPC PASS5 R7")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R7", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R7", out)


if __name__ == "__main__":
    unittest.main()
