"""NPC pass 3 round 13: classic clothing ids are range guarded"""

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


class NpcPass3Round13(unittest.TestCase):
    def test_clothing_id_guard(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local MAX_CLOTHING_ID = 1e15", code, path)
            self.assertIn("local function clothingId", code, path)
            self.assertIn("desc.Shirt = math.floor(cfg.shirtId)", code, path)
            self.assertIn("desc.Pants = math.floor(cfg.pantsId)", code, path)
        spec = r"""
local model = People.build({ id = "x", name = "X", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), shirtId = 123.9, pantsId = 1e16, lines = { "Hi." } })
want(model ~= nil, "built")
want(CAPTURED_DESC.Shirt == 123, "valid shirt id floors, got " .. tostring(CAPTURED_DESC.Shirt))
want(CAPTURED_DESC.Pants == nil, "huge pants id must be ignored, got " .. tostring(CAPTURED_DESC.Pants))
print("PASS NPC PASS3 R13")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS3 R13", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R13", out)


if __name__ == "__main__":
    unittest.main()
