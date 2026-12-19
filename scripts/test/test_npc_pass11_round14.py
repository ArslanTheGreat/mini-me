"""NPC pass 11 round 14: TalkBox.bindRemote disconnects the old remote listener."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round14(unittest.TestCase):

    def test_rebind_disconnects_old(self) -> None:
        for path in (H.BETA / "client" / "TalkBox.luau", H.MAP / "Client" / "TalkBox.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local boundConnection = nil", code, path)
            block = code[code.index("local function bindRemote"):code.index("local function watch()")]
            self.assertIn('if boundConnection and type(boundConnection.Disconnect) == "function" then', block, path)
            self.assertIn("boundConnection:Disconnect()", block, path)
            self.assertIn("return event.OnClientEvent:Connect(TalkBox.say)", block, path)
            self.assertIn("boundConnection = connection", block, path)


if __name__ == "__main__":
    unittest.main()
