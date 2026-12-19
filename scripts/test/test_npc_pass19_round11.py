"""NPC pass 19 round 11: NpcTalk.start guards the OnServerEvent connect inside pcall"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass19Round11(unittest.TestCase):

    def test_on_server_event_connect_pcall(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            block = code[code.index("if not remoteWired then"):code.index("local dressed, prompts")]
            self.assertIn("local okConnect, connection = pcall(function()", block, path)
            self.assertIn("return remote.OnServerEvent:Connect(function(player, action)", block, path)
            self.assertIn("if okConnect then", block, path)
            self.assertNotIn("remoteConnection = remote.OnServerEvent:Connect(function(player, action)", block, path)


if __name__ == "__main__":
    unittest.main()
