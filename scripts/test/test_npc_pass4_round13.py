"""NPC pass 4 round 13: standers turn only to same-level players"""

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


class NpcPass4Round13(unittest.TestCase):
    def test_stander_turn_level_gate(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            body = code[code.index("local function turnBody"):code.index("RunService.Heartbeat:Connect")]
            self.assertIn("math.abs(nearest.Y - here.Y) <= 3.5", body, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local model = People.build({ id = "queue_one", name = "Ida", role = "queue",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), lines = { "Morning." } })
model.Parent = { _children = {} }
People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local root = model:FindFirstChild("HumanoidRootPart")
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = root.Position + vec(2, 6, 0) } end
    return nil
  end } },
}
fireHeartbeat(0.2)
want(math.abs(root.CFrame.LookVector.X) < 0.1, "stander must not turn to a player above, got X " .. tostring(root.CFrame.LookVector.X))
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = root.Position + vec(2, 0, 0) } end
    return nil
  end } },
}
fireHeartbeat(0.2)
want(root.CFrame.LookVector.X > 0.5, "stander still turns to a same-level player, got X " .. tostring(root.CFrame.LookVector.X))
print("PASS NPC PASS4 R13")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R13", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R13", out)


if __name__ == "__main__":
    unittest.main()
