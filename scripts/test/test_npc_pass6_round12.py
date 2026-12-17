"""NPC pass 6 round 12: NpcTalk clipped line punctuation cleanup"""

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


class NpcPass6Round12(unittest.TestCase):

    def test_clip_punctuation(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            clip = code[code.index("local function clipLine"):code.index("local function customLinesFor")]
            self.assertIn('string.gsub(cut, "[,;:]+$", "")', clip, path)
            self.assertIn('string.match(cut, "[%.%!%?]$")', clip, path)
        spec = r"""
local size = NpcTalk.MAX_LINE - 2
local model = makeModel("Person_shopkeeper", "Marlow", "Marlow")
model:SetAttribute("PersonLine", string.rep("a", size) .. ",tail")
local lines = NpcTalk.linesFor("Person_shopkeeper", model)
local wantText = string.rep("a", size) .. "."
want(lines[1] == wantText, "clipped server line cleans comma, got " .. tostring(lines[1]))
local other = makeModel("Person_shopkeeper", "Marlow", "Marlow")
other:SetAttribute("PersonLine", string.rep("b", size) .. ".tail")
local lines2 = NpcTalk.linesFor("Person_shopkeeper", other)
want(lines2[1] == string.rep("b", size) .. ".", "clipped server line avoids doubled stop, got " .. tostring(lines2[1]))
print("PASS NPC PASS6 R12")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS6 R12", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R12", out)


if __name__ == "__main__":
    unittest.main()
