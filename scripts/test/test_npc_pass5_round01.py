"""NPC pass 5 round 01: area tag whitespace trimmed"""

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


class NpcPass5Round01(unittest.TestCase):

    def test_area_trim(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function trimmed", code, path)
            self.assertIn('if type(cfg.area) == "string" then trimmed(cfg.area)', code, path)
            self.assertIn('model:SetAttribute("PersonArea", areaName)', code, path)
        spec = r"""
local function build(id, area)
  local cfg = { id = id, name = id, role = "shop",
    skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
    trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } }
  if area ~= nil then cfg.area = area end
  return People.build(cfg)
end
local a = build("a", "  forge  ")
local b = build("b", "   ")
local c = build("c", nil)
want(a:GetAttribute("PersonArea") == "forge", "trimmed forge area, got " .. tostring(a:GetAttribute("PersonArea")))
want(b:GetAttribute("PersonArea") == "town", "blank area falls back to town, got " .. tostring(b:GetAttribute("PersonArea")))
want(c:GetAttribute("PersonArea") == "town", "missing area stays town")
print("PASS NPC PASS5 R1")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R1", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R1", out)


if __name__ == "__main__":
    unittest.main()
