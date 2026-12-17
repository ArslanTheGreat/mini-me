"""NPC pass 5 round 15: TalkBox hide only tells the server when open"""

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


class NpcPass5Round15(unittest.TestCase):

    def test_hide_notifies_only_open(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            hide = code[code.index("function TalkBox.hide()"):code.index("local function build()")]
            self.assertIn("local wasOpen = box ~= nil and box.Visible", hide, path)
            self.assertIn("if wasOpen and remote and type(remote.FireServer) == \"function\" then", hide, path)
            self.assertIn('remote:FireServer("closed")', hide, path)
        spec = r"""
TalkBox.hide()
want(#talkRemote.sent == 0, "closed box must not notify the server, got " .. tostring(#talkRemote.sent))
talkRemote.OnClientEvent:Fire("Marlow", { "Hello there." })
TalkBox.hide()
want(#talkRemote.sent == 1 and talkRemote.sent[1] == "closed", "open box close still notifies the server")
print("PASS NPC PASS5 R15")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS5 R15", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS5 R15", out)


if __name__ == "__main__":
    unittest.main()
