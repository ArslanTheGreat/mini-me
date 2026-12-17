"""NPC pass 5 round 18: People lines trim and skip blanks"""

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


class NpcPass5Round18(unittest.TestCase):

    def test_person_lines_trimmed(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            build = code[code.index("function People.build"):code.index("local function rigOf")]
            self.assertIn("local one = trimmed(line)", build, path)
            self.assertIn('if one ~= "" then', build, path)
        spec = r"""
local model = People.build({ id = "line_one", name = "Mica", role = "shop",
  skin = Color3.fromRGB(232, 196, 168), shirt = Color3.fromRGB(72, 104, 148),
  trousers = Color3.fromRGB(58, 62, 74), lines = { "   ", "  Hello there  ", "Bye" } })
want(model:GetAttribute("PersonLine") == "Hello there / Bye", "trimmed lines joined, got " .. tostring(model:GetAttribute("PersonLine")))
print("PASS NPC PASS5 R18")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS5 R18", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R18", out)


if __name__ == "__main__":
    unittest.main()
