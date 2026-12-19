"""NPC pass 8 round 05: resting walker turns toward nearby player"""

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


class NpcPass8Round05(unittest.TestCase):

    def test_rest_turns_to_player(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            rest = beat[beat.index("if (entry.rest or 0) > 0 then"):beat.index("local target = entry.waypoints[entry.index]")]
            self.assertIn("turnBody(entry, dt, nearest, best)", rest, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
walker:PivotTo(CFrame.new(10, 3, 0))
local root = walker:FindFirstChild("HumanoidRootPart")
local nearPos = root.Position + vec(-5, 0, 0)
ACTIVE_PLAYERS = {
  { Character = { FindFirstChild = function(_, n)
    if n == "HumanoidRootPart" then return { IsA = function(_, c) return c == "BasePart" end, Position = nearPos } end
    return nil
  end } },
}
fireHeartbeat(0.1)
want(entry.rest ~= nil and entry.rest > 0, "reached waypoint sets rest")
fireHeartbeat(0.3)
want(entry.rest ~= nil and entry.rest > 0, "still resting before next move")
want(root.CFrame.LookVector.X < -0.5,
  "resting walker faces nearby player, got X " .. tostring(root.CFrame.LookVector.X))
print("PASS NPC PASS8 R5")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS8 R5", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R5", out)


if __name__ == "__main__":
    unittest.main()
