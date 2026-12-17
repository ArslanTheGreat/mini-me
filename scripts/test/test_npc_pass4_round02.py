"""NPC pass 4 round 02: idle eye blink"""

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


class NpcPass4Round02(unittest.TestCase):
    def test_idle_blink(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function eyesOf", code, path)
            self.assertIn("local function blinkEyes", code, path)
            idle = code[code.index("local function animateIdle"):code.index("local function animateWalk")]
            self.assertIn("blinkEyes(entry)", idle, path)
        spec = r"""
local model = People.build({ id = "queue_one", name = "Ida", role = "queue", face = "narrow",
  skin = Color3.fromRGB(198, 152, 116), shirt = Color3.fromRGB(206, 158, 84),
  trousers = Color3.fromRGB(90, 84, 70), lines = { "Morning." } })
model.Parent = { _children = {} }
local entry = People.stand(model, CFrame.lookAt(Vector3.new(0, 3, 0), Vector3.new(0, 3, -10)))
local eye = nil
for _, d in ipairs(model:GetDescendants()) do
  if d.Name == "EyeLeft" then eye = d end
end
want(eye ~= nil, "eye frame exists")
entry.phase = 0
entry.clock = 4.06
fireHeartbeat(0)
want(eye.Size.Y < 0.05, "eyes close during blink, got " .. tostring(eye.Size.Y))
entry.clock = 1
fireHeartbeat(0)
want(eye.Size.Y > 0.08, "eyes reopen after blink, got " .. tostring(eye.Size.Y))
print("PASS NPC PASS4 R2")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R2", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R2", out)


if __name__ == "__main__":
    unittest.main()
