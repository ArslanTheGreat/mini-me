"""NPC pass 6 round 17: People invalid colour values fall back"""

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


class NpcPass6Round17(unittest.TestCase):

    def test_invalid_colours(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function validColour", code, path)
            self.assertIn("if not validColour(skin) then", code, path)
            self.assertIn("if not validColour(shirt) then", code, path)
            self.assertIn("if not validColour(trousers) then", code, path)
            self.assertIn("cfg.shirt or AREA_SHIRT[areaName]", code, path)
            self.assertIn("cfg.trousers or AREA_TROUSERS[areaName]", code, path)
        spec = r"""
local model = People.build({ id = "bad", name = "Bad", role = "smith", area = "forge",
  skin = "red", shirt = 123, trousers = "blue", lines = { "Hi." } })
want(model ~= nil, "built")
local hc, tc, lc = CAPTURED_DESC.HeadColor, CAPTURED_DESC.TorsoColor, CAPTURED_DESC.LeftLegColor
want(type(hc) == "table" and hc.R == 214 and hc.G == 170 and hc.B == 134, "invalid skin falls back to forge palette")
want(type(tc) == "table" and tc.R == 104 and tc.G == 84 and tc.B == 78, "invalid shirt falls back to forge palette")
want(type(lc) == "table" and lc.R == 54 and lc.G == 50 and lc.B == 48, "invalid trousers fall back to forge palette")
print("PASS NPC PASS6 R17")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS6 R17", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R17", out)


if __name__ == "__main__":
    unittest.main()
