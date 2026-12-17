"""NPC pass 8 round 02: unknown area tag falls back to town"""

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


class NpcPass8Round02(unittest.TestCase):

    def test_unknown_area(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('if areaName ~= "town" and not AREA_SKIN[areaName] then', code, path)
        spec = r"""
local model = People.build({ id = "ghost", name = "Ghost", role = "shop", area = "nowhere",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "Hi." } })
want(model ~= nil, "unknown area still builds")
want(model:GetAttribute("PersonArea") == "town",
  "unknown area falls back to town, got " .. tostring(model:GetAttribute("PersonArea")))
local forge = People.build({ id = "smith", name = "Bram", role = "forge", area = "forge",
  skin = Color3.fromRGB(214, 170, 134), lines = { "Hi." } })
want(forge:GetAttribute("PersonArea") == "forge", "known forge area kept")
want(forge:GetAttribute("PersonFace") == "narrow", "known forge face kept")
print("PASS NPC PASS8 R2")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS8 R2", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R2", out)


if __name__ == "__main__":
    unittest.main()
