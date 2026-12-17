"""NPC pass 6 round 14: TalkBox hide clears visible text"""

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


class NpcPass6Round14(unittest.TestCase):

    def test_hide_clears_text(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            self.assertIn('who.Text = ""', hide, path)
            self.assertIn('rows[index].Text = ""', hide, path)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
want(who.Text == "MARLOW", "speaker shown")
want(box:FindFirstChild("Line1").Text == "Hello there.", "line shown")
TalkBox.hide()
want(who.Text == "", "hide clears speaker text, got " .. tostring(who.Text))
want(box:FindFirstChild("Line1").Text == "", "hide clears line text, got " .. tostring(box:FindFirstChild("Line1").Text))
print("PASS NPC PASS6 R14")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS6 R14", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS6 R14", out)


if __name__ == "__main__":
    unittest.main()
