"""NPC pass 8 round 12: NpcTalk punctuation-only lines are dropped"""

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


class NpcPass8Round12(unittest.TestCase):

    def test_punctuation_only_lines(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            clip = code[code.index("local function clipLine"):code.index("local function customLinesFor")]
            self.assertIn('if cut == "" then', clip, path)
            self.assertIn('if line ~= "" then', clip, path)
        spec = r"""
local model = makeModel("Person_shopkeeper", "Marlow", "Marlow")
model:SetAttribute("PersonLine", ", / : / Hello.")
local lines = NpcTalk.linesFor("Person_shopkeeper", model)
want(#lines == 1 and lines[1] == "Hello.",
  "punctuation-only lines dropped, got " .. tostring(#lines) .. " " .. tostring(lines[1]))
print("PASS NPC PASS8 R12")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS8 R12", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS8 R12", out)


if __name__ == "__main__":
    unittest.main()
