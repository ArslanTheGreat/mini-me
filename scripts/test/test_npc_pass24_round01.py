"""NPC pass 24 round 01: TalkBox.hide guards the open-state box.Visible read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass24Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "client/TalkBox.luau", H.MAP / "Client/TalkBox.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function TalkBox.hide()'):code.index('local function build()')]
                flat = " ".join(block.split())
                self.assertIn('local okOpen, wasOpen = pcall(function() local wasOpen = box ~= nil and box.Visible return wasOpen end)', flat, path)
                self.assertIn('if not okOpen then wasOpen = false end', flat, path)
                self.assertIn('local wasOpen = box ~= nil and box.Visible', block, path)
                self.assertIn('if wasOpen and remote and type(remote.FireServer) == "function" then', block, path)


if __name__ == "__main__":
    unittest.main()
