"""NPC pass 4 round 18: TalkBox rejects a non-string speaker name"""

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


class NpcPass4Round18(unittest.TestCase):
    def test_talkbox_name_type(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn('if type(name) == "string" then', code, path)
        src = H.text(H.BETA / "client" / "TalkBox.luau")
        spec = r"""
talkRemote.OnClientEvent:Fire({ bad = true }, { "Hello." })
want(box.Visible == true, "box opens")
want(who.Text == "VILLAGER", "non-string speaker falls back to VILLAGER, got " .. tostring(who.Text))
print("PASS NPC PASS4 R18")
"""
        code, out = H.run_luau(H.talkbox_shim(), src, spec, "PASS NPC PASS4 R18", "return TalkBox")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS4 R18", out)


if __name__ == "__main__":
    unittest.main()
