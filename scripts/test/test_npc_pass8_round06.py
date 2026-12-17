"""NPC pass 8 round 06: non-finite talk hold does not freeze a walker"""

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


class NpcPass8Round06(unittest.TestCase):

    def test_nonfinite_hold(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            beat = code[code.index("RunService.Heartbeat:Connect"):]
            self.assertIn("finite(hold) and hold > os.clock()", beat, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local walker = People.build({ id = "walker_one", name = "Toby", role = "walk",
  skin = Color3.fromRGB(244, 212, 188), shirt = Color3.fromRGB(198, 84, 72),
  trousers = Color3.fromRGB(78, 68, 56), lines = { "Fine day." } })
walker.Parent = { _children = {} }
local entry = People.walkLoop(walker, { Vector3.new(0, 3, 0), Vector3.new(10, 3, 0) }, 4.5)
walker:SetAttribute("HG_TalkHold", math.huge)
fireHeartbeat(0.1)
want(entry.pause == nil or entry.pause <= 0,
  "infinite hold must not pause walker, got " .. tostring(entry.pause))
walker:SetAttribute("HG_TalkHold", os.clock() + 5)
fireHeartbeat(0.1)
want(entry.pause ~= nil and entry.pause > 0, "finite future hold still pauses")
print("PASS NPC PASS8 R6")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS8 R6", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R6", out)


if __name__ == "__main__":
    unittest.main()
