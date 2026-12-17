"""NPC pass 4 round 12: PersonOutfit attribute records clothing ids"""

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


class NpcPass4Round12(unittest.TestCase):
    def test_person_outfit_attribute(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('model:SetAttribute("PersonOutfit",', code, path)
        spec = r"""
local base = { name = "A", role = "shop", skin = Color3.fromRGB(232, 196, 168),
  shirt = Color3.fromRGB(72, 104, 148), trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } }
local a = People.build({ id = "a", name = base.name, role = base.role, skin = base.skin,
  shirt = base.shirt, trousers = base.trousers, lines = base.lines, shirtId = 1234, pantsId = 5678 })
local b = People.build({ id = "b", name = base.name, role = base.role, skin = base.skin,
  shirt = base.shirt, trousers = base.trousers, lines = base.lines })
want(a ~= nil and b ~= nil, "built")
want(a:GetAttribute("PersonOutfit") == "1234:5678", "outfit attribute, got " .. tostring(a:GetAttribute("PersonOutfit")))
want(b:GetAttribute("PersonOutfit") == "0:0", "default outfit attribute, got " .. tostring(b:GetAttribute("PersonOutfit")))
print("PASS NPC PASS4 R12")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS4 R12", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R12", out)


if __name__ == "__main__":
    unittest.main()
