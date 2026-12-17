"""NPC pass 5 round 06: double blink every other cycle"""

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


class NpcPass5Round06(unittest.TestCase):

    def test_double_blink(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("% 8.8", code, path)
            self.assertIn("cycle > 8.7", code, path)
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
entry.phase = 0
entry.clock = 8.75
fireHeartbeat(0)
want(eye.Size.Y < 0.05, "second blink closes eyes, got " .. tostring(eye.Size.Y))
entry.clock = 4.3
fireHeartbeat(0)
want(eye.Size.Y > 0.08, "eyes are open between blinks, got " .. tostring(eye.Size.Y))
entry.clock = 4.06
fireHeartbeat(0)
want(eye.Size.Y < 0.05, "first blink still closes eyes")
print("PASS NPC PASS5 R6")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R6", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R6", out)


if __name__ == "__main__":
    unittest.main()
