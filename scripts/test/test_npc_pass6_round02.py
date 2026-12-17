"""NPC pass 6 round 02: area skin palette"""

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


class NpcPass6Round02(unittest.TestCase):

    def test_area_skin_palette(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local AREA_SKIN = {", code, path)
            self.assertIn("cfg.skin or AREA_SKIN[areaName]", code, path)
        spec = r"""
local forge = People.build({ id = "f", name = "F", role = "smith", area = "forge", lines = { "Hi." } })
local hc = CAPTURED_DESC.HeadColor
want(hc.R == 214 and hc.G == 170 and hc.B == 134, "forge skin fallback, got " .. tostring(hc.R) .. "," .. tostring(hc.G) .. "," .. tostring(hc.B))
local over = People.build({ id = "o", name = "O", role = "smith", area = "forge",
  skin = Color3.fromRGB(1, 2, 3), lines = { "Hi." } })
want(CAPTURED_DESC.HeadColor.R == 1, "explicit skin still wins")
local town = People.build({ id = "t", name = "T", role = "shop", lines = { "Hi." } })
want(CAPTURED_DESC.HeadColor.R == 232 and CAPTURED_DESC.HeadColor.G == 196, "town keeps the old default skin")
print("PASS NPC PASS6 R2")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R2", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R2", out)


if __name__ == "__main__":
    unittest.main()
