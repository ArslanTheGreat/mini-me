"""NPC pass 3 round 01: area tags and PersonArea attribute"""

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


class NpcPass3Round01(unittest.TestCase):
    def test_folk_have_area_tags(self) -> None:
        town = H.text(H.BETA / "server" / "TownFolk.luau")
        folk = town[town.index("local FOLK = {"):town.index("local function floorAt")]
        entries = re.findall(r'id = "([^"]+)".*?area = "([^"]+)"', folk, re.S)
        self.assertEqual(9, len(entries), entries)
        self.assertEqual({
            "shopkeeper": "shop", "queue_one": "plaza", "queue_two": "plaza",
            "well_keeper": "well", "smith": "forge", "walker_one": "street",
            "walker_two": "street", "sweeper": "plaza", "sitter": "plaza",
        }, dict(entries))
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('model:SetAttribute("PersonArea",', code, path)
            self.assertIn('if type(cfg.area) == "string"', code, path)
            self.assertIn('"town"', code, path)
        spec = r"""
local base = { name = "X", role = "shop", skin = Color3.fromRGB(232, 196, 168),
  shirt = Color3.fromRGB(72, 104, 148), trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } }
local shop = { id = "shopkeeper", area = "shop", name = base.name, role = base.role,
  skin = base.skin, shirt = base.shirt, trousers = base.trousers, lines = base.lines }
local a = People.build(shop)
want(a ~= nil, "built")
want(a:GetAttribute("PersonArea") == "shop", "area attr, got " .. tostring(a:GetAttribute("PersonArea")))
local plain = { id = "plain", name = "Plain", role = "shop", skin = base.skin,
  shirt = base.shirt, trousers = base.trousers, lines = base.lines }
local b = People.build(plain)
want(b ~= nil, "built plain")
want(b:GetAttribute("PersonArea") == "town", "default town, got " .. tostring(b:GetAttribute("PersonArea")))
print("PASS NPC PASS3 R1")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R1", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R1", out)


if __name__ == "__main__":
    unittest.main()
