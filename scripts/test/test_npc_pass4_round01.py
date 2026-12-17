"""NPC pass 4 round 01: face expressions and PersonFace attribute"""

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


class NpcPass4Round01(unittest.TestCase):
    def test_face_expressions_and_attribute(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('model:SetAttribute("PersonFace",', code, path)
            self.assertIn("local eyeY, mouthY", code, path)
            self.assertIn("e.Position = UDim2.fromScale(x, eyeY)", code, path)
            self.assertIn("mouth.Position = UDim2.fromScale(0.4, mouthY)", code, path)
        spec = r"""
local function make(id, face)
  return People.build({ id = id, name = id, role = "shop", face = face,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
end
local function part(model, name)
  for _, d in ipairs(model:GetDescendants()) do
    if d.Name == name then return d end
  end
  return nil
end
local narrow = make("narrow", "narrow")
local bright = make("bright", "bright")
local round = make("round", nil)
local ne, nm = part(narrow, "EyeLeft"), part(narrow, "Mouth")
local be, bm = part(bright, "EyeLeft"), part(bright, "Mouth")
local re, rm = part(round, "EyeLeft"), part(round, "Mouth")
want(math.abs(re.Position.Y - 0.38) < 0.001, "round eyes stay at 0.38")
want(math.abs(ne.Position.Y - 0.40) < 0.001, "narrow eyes sit lower, got " .. tostring(ne.Position.Y))
want(math.abs(be.Position.Y - 0.36) < 0.001, "bright eyes sit higher, got " .. tostring(be.Position.Y))
want(math.abs(rm.Position.Y - 0.66) < 0.001, "round mouth stays at 0.66")
want(math.abs(nm.Position.Y - 0.68) < 0.001, "narrow mouth sits lower, got " .. tostring(nm.Position.Y))
want(math.abs(bm.Position.Y - 0.64) < 0.001, "bright mouth sits higher, got " .. tostring(bm.Position.Y))
want(narrow:GetAttribute("PersonFace") == "narrow", "PersonFace narrow")
want(round:GetAttribute("PersonFace") == "round", "PersonFace defaults to round")
print("PASS NPC PASS4 R1")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R1", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R1", out)


if __name__ == "__main__":
    unittest.main()
