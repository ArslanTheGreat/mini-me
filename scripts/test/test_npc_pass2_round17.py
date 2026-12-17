"""NPC pass 2 round 17: long talk lines trim at a word boundary, not mid-word."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass2Round17(unittest.TestCase):
    def test_long_line_trimmed_at_word(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('string.match(cut, "^(.*)%s")', code, path)
            self.assertIn("cut = space", code, path)
        src = H.text(H.BETA / "client" / "TalkBox.luau")
        spec = r"""
local long = "The quick brown fox jumps over the lazy dog and keeps running"
talkRemote.OnClientEvent:Fire("Marlow", { long })
local shown = box:GetAttribute("TalkText")
want(shown ~= nil and #shown <= 46, "line must stay within 46 letters, got " .. tostring(shown))
want(shown == "The quick brown fox jumps over the lazy dog.", "line must end on a word boundary, got " .. tostring(shown))
print("PASS NPC PASS2 R17")
"""
        code_run, out = H.run_luau(H.talkbox_shim(), src, spec, "PASS NPC PASS2 R17", "return TalkBox")
        self.assertEqual(0, code_run, out)
        self.assertIn("PASS NPC PASS2 R17", out)


if __name__ == "__main__":
    unittest.main()
