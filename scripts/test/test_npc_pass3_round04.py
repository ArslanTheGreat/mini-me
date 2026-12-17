"""NPC pass 3 round 04: face styles vary eyes and mouth"""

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


class NpcPass3Round04(unittest.TestCase):
    def test_face_styles(self) -> None:
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        faces = re.findall(r'id = "([^"]+)".*?face = "([^"]+)"', folk, re.S)
        self.assertEqual(9, len(faces), faces)
        self.assertTrue({v for _, v in faces} <= {"round", "narrow", "bright"})
        self.assertGreaterEqual(len({v for _, v in faces}), 2)
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('style == "narrow"', code, path)
            self.assertIn('style == "bright"', code, path)
            self.assertIn("cfg.face", code, path)
        spec = r"""
local function make(id, face)
  return People.build({ id = id, name = id, role = "shop", face = face,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
end
local function part(model, name, recursive)
  for _, d in ipairs(model:GetDescendants()) do
    if d.Name == name then return d end
  end
  return nil
end
local narrow = make("narrow", "narrow")
local eye = part(narrow, "EyeLeft")
local mouth = part(narrow, "Mouth")
want(eye ~= nil and mouth ~= nil, "face parts exist")
want(math.abs(eye.Size.X - 0.09) < 0.001, "narrow eye width, got " .. tostring(eye.Size.X))
want(math.abs(mouth.Size.X - 0.16) < 0.001, "narrow mouth width, got " .. tostring(mouth.Size.X))
local bright = make("bright", "bright")
local be = part(bright, "EyeLeft")
local bm = part(bright, "Mouth")
want(math.abs(be.Size.X - 0.11) < 0.001, "bright eye width, got " .. tostring(be.Size.X))
want(math.abs(bm.Size.X - 0.24) < 0.001, "bright mouth width, got " .. tostring(bm.Size.X))
print("PASS NPC PASS3 R4")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R4", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R4", out)


if __name__ == "__main__":
    unittest.main()
