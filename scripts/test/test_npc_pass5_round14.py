"""NPC pass 5 round 14: TalkBox hide clears stale talk attributes"""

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


class NpcPass5Round14(unittest.TestCase):

    def test_hide_clears_attributes(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            self.assertIn('box:SetAttribute("TalkLines", 0)', hide, path)
            self.assertIn('box:SetAttribute("TalkWho", "")', hide, path)
            self.assertIn('box:SetAttribute("TalkText", "")', hide, path)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(box:GetAttribute("TalkLines") == 1, "one line shown")
TalkBox.hide()
want(box:GetAttribute("TalkLines") == 0, "hide clears line count")
want(box:GetAttribute("TalkWho") == "", "hide clears speaker, got " .. tostring(box:GetAttribute("TalkWho")))
want(box:GetAttribute("TalkText") == "", "hide clears text, got " .. tostring(box:GetAttribute("TalkText")))
print("PASS NPC PASS5 R14")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS5 R14", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R14", out)


if __name__ == "__main__":
    unittest.main()
