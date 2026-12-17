"""NPC pass 5 round 09: head scan range varies by area"""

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


class NpcPass5Round09(unittest.TestCase):

    def test_area_scan_range(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            stand = code[code.index("function People.stand"):code.index("local function waypointOk")]
            self.assertIn("scanScale = scanScale", stand, path)
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("* 0.28 * scanScale", idle, path)
            self.assertIn("* 0.35", idle, path)
        spec = r"""
ACTIVE_PLAYERS = {}
local function make(id, area)
  return People.build({ id = id, name = id, role = "sit", area = area,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
end
local street = make("street", "street")
local forge = make("forge", "forge")
street.Parent = { _children = {} }
forge.Parent = { _children = {} }
local a = People.stand(street, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local b = People.stand(forge, CFrame.lookAt(Vector3.new(30, 3, 0), Vector3.new(30, 3, -10)))
a.phase = 0
a.clock = 1.5
b.phase = 0
b.clock = 1.5
fireHeartbeat(0.2)
local sn = street:FindFirstChild("Neck", true)
local fn = forge:FindFirstChild("Neck", true)
want(math.abs(sn.C0.RY or 0) > math.abs(fn.C0.RY or 0) + 0.05,
  "street scan is wider than forge, street " .. tostring(sn.C0.RY) .. " forge " .. tostring(fn.C0.RY))
print("PASS NPC PASS5 R9")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R9", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R9", out)


if __name__ == "__main__":
    unittest.main()
