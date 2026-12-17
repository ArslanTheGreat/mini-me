"""NPC pass 7 round 20: TalkBox server-ended talk skips the extra closed handshake"""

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


class NpcPass7Round20(unittest.TestCase):

    def test_quiet_server_close(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local quietClose = false", code, path)
            hide = code[code.index("function TalkBox.hide"):code.index("local function build()")]
            self.assertIn("if not quietClose then", hide, path)
            say = code[code.index("function TalkBox.say"):code.index("build()\nplace()")]
            self.assertGreaterEqual(say.count("quietClose = true"), 2, path)
            self.assertIn("if wasOpen and remote and type(remote.FireServer) == \"function\" then", hide, path)
        spec = r"""
talkRemote.OnClientEvent:Fire("Marlow", { "Hello." })
want(box.Visible == true, "box opens")
talkRemote.OnClientEvent:Fire("Marlow", {})
want(box.Visible == false, "empty lines close the box")
want(#talkRemote.sent == 0, "server-ended talk must not send closed back, got " .. tostring(#talkRemote.sent))
talkRemote.OnClientEvent:Fire("Marlow", { "Hello." })
TalkBox.hide()
want(talkRemote.sent[#talkRemote.sent] == "closed", "manual close still tells the server")
print("PASS NPC PASS7 R20")
"""
        code, out = H.run_luau(H.talkbox_shim(), H.text(H.BETA / "client" / "TalkBox.luau"), spec, "PASS NPC PASS7 R20", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R20", out)


if __name__ == "__main__":
    unittest.main()
