"""NPC pass 7 round 14: People pauses a walker held in talk"""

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


class NpcPass7Round14(unittest.TestCase):

    def test_people_honours_hold(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            # Pass 19 round 6: the hold attribute read is guarded inside pcall.
            self.assertIn("local okHold, hold = pcall(function()", beat, path)
            self.assertIn('return entry.model:GetAttribute("HG_TalkHold")', beat, path)
            self.assertIn("hold > os.clock()", beat, path)
            self.assertIn("entry.pause = math.max(entry.pause or 0, 1.2)", beat, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
walker:SetAttribute("HG_TalkHold", os.clock() + 5)
table.clear(MOVES)
fireHeartbeat(0.1)
want(entry.pause ~= nil and entry.pause > 0, "talk hold pauses the walker, got " .. tostring(entry.pause))
want(#MOVES >= 1, "held walker gets a stop target")
local last = MOVES[#MOVES]
want(math.abs(last.X) < 0.01 and math.abs(last.Z) < 0.01, "held walker stops on its spot")
walker:SetAttribute("HG_TalkHold", os.clock() - 1)
table.clear(MOVES)
entry.pause = 0
entry.paused = false
fireHeartbeat(0.1)
want(entry.pause == nil or entry.pause <= 0, "expired hold does not pause walker, got " .. tostring(entry.pause))
print("PASS NPC PASS7 R14")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R14", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R14", out)


if __name__ == "__main__":
    unittest.main()
