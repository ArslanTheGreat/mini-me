"""NPC pass 14 round 13: TalkBox.bindRemote wraps the OnClientEvent connect in pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass14Round13(unittest.TestCase):

    def test_bind_connect_pcall(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("local function bindRemote"):code.index("local function watch")]
            self.assertIn("local okConnect, connection = pcall(function()", block, path)
            self.assertIn("return event.OnClientEvent:Connect(TalkBox.say)", block, path)
            self.assertIn("if okConnect then", block, path)
            self.assertIn("boundConnection = connection", block, path)
            self.assertNotIn("boundConnection = event.OnClientEvent:Connect(TalkBox.say)", block, path)


if __name__ == "__main__":
    unittest.main()
