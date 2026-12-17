"""NPC pass 5 round 02: area default face style"""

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


class NpcPass5Round02(unittest.TestCase):

    def test_area_default_face(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local AREA_FACE = {", code, path)
            self.assertIn("forge = \"narrow\"", code, path)
            self.assertIn("faceOn(head, cfg.accent or cfg.hair or shirt, cfg.hair or cfg.accent or shirt, faceStyle)", code, path)
        spec = r"""
local function make(id, area, face)
  local cfg = { id = id, name = id, role = "shop", area = area,
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } }
  if face ~= nil then cfg.face = face end
  return People.build(cfg)
end
local function part(model, name)
  for _, d in ipairs(model:GetDescendants()) do
    if d.Name == name then return d end
  end
  return nil
end
local forge = make("f", "forge", nil)
local street = make("s", "street", nil)
local shop = make("p", "shop", nil)
local explicit = make("e", "forge", "round")
want(forge:GetAttribute("PersonFace") == "narrow", "forge face defaults narrow, got " .. tostring(forge:GetAttribute("PersonFace")))
want(math.abs(part(forge, "EyeLeft").Position.Y - 0.40) < 0.001, "forge eyes use narrow height")
want(street:GetAttribute("PersonFace") == "bright", "street face defaults bright")
want(math.abs(part(street, "EyeLeft").Position.Y - 0.36) < 0.001, "street eyes use bright height")
want(shop:GetAttribute("PersonFace") == "round", "shop face defaults round")
want(math.abs(part(shop, "EyeLeft").Position.Y - 0.38) < 0.001, "shop eyes use round height")
want(explicit:GetAttribute("PersonFace") == "round", "explicit face still wins")
print("PASS NPC PASS5 R2")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R2", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R2", out)


if __name__ == "__main__":
    unittest.main()
