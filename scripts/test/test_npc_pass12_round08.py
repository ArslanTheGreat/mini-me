"""NPC pass 12 round 08: NpcTalk.start disconnects the old server remote listener"""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass12Round08(unittest.TestCase):

    def test_round(self) -> None:
        for path in (H.BETA / "server" / "NpcTalk.luau", H.MAP / "Server" / "NpcTalk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local remoteConnection: any = nil", code, path)
            block = code[code.index("function NpcTalk.start"):code.index("local dressed, prompts, totalPrompts")]
            self.assertIn('if remoteConnection and type(remoteConnection.Disconnect) == "function" then', block, path)
            self.assertIn("remoteConnection:Disconnect()", block, path)
            # Pass 19 round 11: the connect is guarded inside pcall and stored on success.
            self.assertIn("local okConnect, connection = pcall(function()", block, path)
            self.assertIn("return remote.OnServerEvent:Connect(function(player, action)", block, path)
            self.assertIn("remoteConnection = connection", block, path)


if __name__ == "__main__":
    unittest.main()
