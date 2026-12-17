"""NPC pass 4 round 03: idle weight shift"""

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


class NpcPass4Round03(unittest.TestCase):
    def test_idle_weight_shift(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("local sway = math.sin", idle, path)
            self.assertIn("math.rad(1.4) * sway", idle, path)
        spec = r"""
local model = People.build({ id = "queue_two", name = "Nell", role = "queue",
  skin = Color3.fromRGB(150, 106, 74), shirt = Color3.fromRGB(126, 92, 140),
  trousers = Color3.fromRGB(64, 72, 90), lines = { "Morning." } })
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local leftHip = model:FindFirstChild("Left Hip", true)
local rightHip = model:FindFirstChild("Right Hip", true)
entry.phase = 0
entry.clock = 1.0
fireHeartbeat(0)
want(leftHip.C0.RZ ~= nil and math.abs(leftHip.C0.RZ) > 0.01, "left hip shifts at idle, got " .. tostring(leftHip.C0.RZ))
want(rightHip.C0.RZ ~= nil and math.abs(rightHip.C0.RZ) > 0.01, "right hip shifts at idle, got " .. tostring(rightHip.C0.RZ))
entry.clock = 0
fireHeartbeat(0)
want(math.abs(leftHip.C0.RZ or 0) < 0.001, "weight shift returns to center")
print("PASS NPC PASS4 R3")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R3", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R3", out)


if __name__ == "__main__":
    unittest.main()
