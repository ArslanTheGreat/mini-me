"""NPC pass 8 round 01: People.build dedupes stored talk lines"""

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


class NpcPass8Round01(unittest.TestCase):

    def test_dedupe_lines(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local seenLine = {}", code, path)
            self.assertIn("not seenLine[one]", code, path)
        spec = r"""
local model = People.build({ id = "talker", name = "Talker", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74),
  lines = { "Hello.", " Hello. ", "", "Second.", "Second." } })
want(model:GetAttribute("PersonLine") == "Hello. / Second.",
  "duplicate and blank lines dropped, got " .. tostring(model:GetAttribute("PersonLine")))
print("PASS NPC PASS8 R1")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS8 R1", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R1", out)


if __name__ == "__main__":
    unittest.main()
