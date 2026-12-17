"""NPC pass 5 round 17: TalkBox short line drops trailing comma"""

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


class NpcPass5Round17(unittest.TestCase):

    def test_short_punctuation(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            short = code[code.index("local function short"):code.index("local function stopWalk")]
            self.assertIn('string.gsub(cut, "[,;:]+$", "")', short, path)
            self.assertIn('string.match(cut, "[%.%!%?]$")', short, path)
        spec = r"""
local long = string.rep("a", 44) .. ",tail"
talkRemote.OnClientEvent:Fire("Marlow", { long })
local shown = box:GetAttribute("TalkText")
local wantText = string.rep("a", 44) .. "."
want(shown == wantText, "trailing comma removed before full stop, got " .. tostring(shown))
want(#shown <= 46, "still within the line limit")
talkRemote.OnClientEvent:Fire("Marlow", { "Hello." })
want(box:GetAttribute("TalkText") == "Hello.", "normal lines unchanged")
print("PASS NPC PASS5 R17")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS5 R17", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R17", out)


if __name__ == "__main__":
    unittest.main()
