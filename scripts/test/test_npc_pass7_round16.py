"""NPC pass 7 round 16: NpcTalk short lines clean trailing punctuation"""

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


class NpcPass7Round16(unittest.TestCase):

    def test_npctalk_short_punctuation(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            clip = code[code.index("local function clipLine"):code.index("local function customLinesFor")]
            self.assertIn('local tail = string.gsub(line, "[,;:]+$", "")', clip, path)
            self.assertIn('if not string.match(line, "[%.%!%?]$") then', clip, path)
        spec = r"""
local model = makeModel("Person_shopkeeper", "Marlow", "Marlow")
model:SetAttribute("PersonLine", "Hello, / Wait:")
local lines = NpcTalk.linesFor("Person_shopkeeper", model)
want(#lines == 2 and lines[1] == "Hello." and lines[2] == "Wait.", "short server lines end cleanly, got " .. tostring(lines[1]) .. " | " .. tostring(lines[2]))
print("PASS NPC PASS7 R16")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS7 R16", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R16", out)


if __name__ == "__main__":
    unittest.main()
