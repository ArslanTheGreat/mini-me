"""NPC pass 13 round 06: NpcTalk Triggered wraps both FireClient sends in pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass13Round06(unittest.TestCase):

    def test_talk_send_pcall(self) -> None:
        import re
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertRegex(code, r"pcall\(function\(\)\s*remote:FireClient\(player, displayName, lines\)\s*end\)", str(path))
            self.assertRegex(code, r"pcall\(function\(\)\s*remote:FireClient\(player, displayName, \{\}\)\s*end\)", str(path))


if __name__ == "__main__":
    unittest.main()
