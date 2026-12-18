"""NPC pass 25 round 02: TalkBox.bindRemote guards the old connection Disconnect check and call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass25Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okOld, canDisconnect = pcall(function() if boundConnection and type(boundConnection.Disconnect) == "function" then return true end return false end)', flat, path)
                self.assertIn('if okOld and canDisconnect then', flat, path)
                self.assertIn('if boundConnection and type(boundConnection.Disconnect) == "function" then', block, path)
                self.assertIn('boundConnection:Disconnect()', block, path)


if __name__ == "__main__":
    unittest.main()
