"""NPC pass 3 round 14: NpcTalk server clips lines at word boundaries"""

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


class NpcPass3Round14(unittest.TestCase):
    def test_npctalk_clip_word_safe(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            clip = code[code.index("local function clipLine"):code.index("local function customLinesFor")]
            self.assertIn('string.match(cut, "^(.*)%s")', clip, path)
            self.assertIn("cut = space", clip, path)
        spec = r"""
local marlow = makeModel("Person_shopkeeper", "Marlow", "Marlow")
marlow:SetAttribute("PersonLine", "The quick brown fox jumps over the lazy dog and keeps running")
WORKSPACE_MODELS = { marlow }
local player = { Name = "Tester" }
NpcTalk.start()
marlow:FindFirstChild("HG_TalkPrompt").Triggered:Fire(player)
want(#SENT == 1, "one talk sent")
want(SENT[1].lines[1] == "The quick brown fox jumps over the lazy dog.", "server must trim at a word, got " .. tostring(SENT[1].lines[1]))
print("PASS NPC PASS3 R14")
"""
        code, out = H.run_luau(H.NPC_SHIM, H.text(H.BETA / "server" / "NpcTalk.luau"), spec, "PASS NPC PASS3 R14", "return NpcTalk")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS3 R14", out)


if __name__ == "__main__":
    unittest.main()
