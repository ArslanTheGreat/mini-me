"""NPC pass 5 round 05: area fallback outfit colours"""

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


class NpcPass5Round05(unittest.TestCase):

    def test_area_outfit_colours(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local AREA_SHIRT = {", code, path)
            self.assertIn("local AREA_TROUSERS = {", code, path)
            self.assertIn("cfg.shirt or AREA_SHIRT[areaName]", code, path)
            self.assertIn("cfg.trousers or AREA_TROUSERS[areaName]", code, path)
        spec = r"""
local forge = People.build({ id = "f", name = "F", role = "smith", area = "forge",
  skin = Color3.fromRGB(232, 196, 168), lines = { "Hi." } })
local tc = CAPTURED_DESC.TorsoColor
local lc = CAPTURED_DESC.LeftLegColor
want(tc.R == 104 and tc.G == 84 and tc.B == 78, "forge shirt fallback, got " .. tostring(tc.R) .. "," .. tostring(tc.G) .. "," .. tostring(tc.B))
want(lc.R == 54 and lc.G == 50 and lc.B == 48, "forge trousers fallback, got " .. tostring(lc.R) .. "," .. tostring(lc.G) .. "," .. tostring(lc.B))
local over = People.build({ id = "o", name = "O", role = "smith", area = "forge",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(1, 2, 3), trousers = Color3.fromRGB(4, 5, 6), lines = { "Hi." } })
want(CAPTURED_DESC.TorsoColor.R == 1 and CAPTURED_DESC.LeftLegColor.R == 4, "explicit colours still win")
local plain = People.build({ id = "p", name = "P", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), lines = { "Hi." } })
want(CAPTURED_DESC.TorsoColor.R == 72 and CAPTURED_DESC.LeftLegColor.R == 58, "town keeps the old default colours")
print("PASS NPC PASS5 R5")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R5", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R5", out)


if __name__ == "__main__":
    unittest.main()
