"""NPC pass 4 round 14: idle head look ignores players on another level"""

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


class NpcPass4Round14(unittest.TestCase):
    def test_idle_head_level_gate(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("math.abs(nearest.Y - entry.root.Position.Y) <= 4", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local model = People.build({ id = "well_keeper", name = "Sedge", role = "well",
  skin = Color3.fromRGB(112, 78, 56), shirt = Color3.fromRGB(86, 128, 96),
  trousers = Color3.fromRGB(50, 54, 62), lines = { "Morning." } })
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local root = model:FindFirstChild("HumanoidRootPart")
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { Position = root.Position + vec(3, 8, 0) } end
    return nil
  end } },
}
entry.phase = 0
entry.clock = 0
fireHeartbeat(0.2)
local neck = model:FindFirstChild("Neck", true)
want(math.abs(neck.C0.RY or 0) < 0.1, "head must not track a player on another level, got RY " .. tostring(neck.C0.RY))
print("PASS NPC PASS4 R14")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R14", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R14", out)


if __name__ == "__main__":
    unittest.main()
