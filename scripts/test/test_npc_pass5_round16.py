"""NPC pass 5 round 16: NpcTalk custom lines drop repeats"""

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


class NpcPass5Round16(unittest.TestCase):

    def test_custom_lines_dedupe(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            custom = code[code.index("local function customLinesFor"):code.index("function NpcTalk.linesFor")]
            self.assertIn("local seenLine = {}", custom, path)
            self.assertIn("not seenLine[line]", custom, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow:SetAttribute("PersonLine", "Hello. / Hello. / Bye.")
local lines = NpcTalk.linesFor("Person_shopkeeper", marlow)
want(#lines == 2, "duplicate custom line removed, got " .. tostring(#lines))
want(lines[1] == "Hello." and lines[2] == "Bye.", "first copies kept in order")
print("PASS NPC PASS5 R16")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS5 R16", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R16", out)


if __name__ == "__main__":
    unittest.main()
