"""NPC pass 6 round 08: idle sway scale by area"""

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


class NpcPass6Round08(unittest.TestCase):

    def test_sway_area(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            stand = code[code.index("function People.stand"):code.index("local function waypointOk")]
            self.assertIn("swayScale = swayScale", stand, path)
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local sway = math.sin", idle, path)
            self.assertIn("(entry.swayScale or 1)", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local function make(id, area)
  local model = People.build({ id = id, name = id, role = "sit", area = area,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
  model.Parent = { _children = {} }
  local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
  entry.phase = 0
  entry.clock = 1
  return model, entry
end
local plaza = make("plaza", "plaza")
local forge = make("forge", "forge")
fireHeartbeat(0)
local ph = plaza:FindFirstChild("Left Hip", true)
local fh = forge:FindFirstChild("Left Hip", true)
local p = math.abs(ph.C0.RZ or 0)
local f = math.abs(fh.C0.RZ or 0)
want(p > f + 0.005, "plaza sways more than forge, plaza " .. tostring(p) .. " forge " .. tostring(f))
print("PASS NPC PASS6 R8")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R8", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R8", out)


if __name__ == "__main__":
    unittest.main()
