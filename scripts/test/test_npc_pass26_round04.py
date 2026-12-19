"""NPC pass 26 round 04: TalkBox.hide guards the close-message eligibility check inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round04(unittest.TestCase):
    def test_round04_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.hide()'):code.index('local function build()')]
                flat = " ".join(block.split())
                self.assertIn('local okClose, canClose = pcall(function() if wasOpen and remote and type(remote.FireServer) == "function" then return true end return false end)', flat, path)
                self.assertIn('if okClose and canClose then', flat, path)
                self.assertIn('if wasOpen and remote and type(remote.FireServer) == "function" then', block, path)
                self.assertIn('remote:FireServer("closed")', block, path)


if __name__ == "__main__":
    unittest.main()
