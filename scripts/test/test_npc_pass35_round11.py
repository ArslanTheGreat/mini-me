"""NPC pass 35 round 11: NpcTalk trigger guards previous press time read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round11(unittest.TestCase):
    def test_round11_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('remote:FireClient(player, displayName, lines)')]
                flat = " ".join(block.split())
                self.assertIn('local okPrevAt, previousAt = pcall(function() local previousAt = previous and previous.at return previousAt end)', flat, path)
                self.assertIn('if not okPrevAt then previousAt = nil end', flat, path)
                self.assertIn('local previousAt = previous and previous.at', flat, path)

if __name__ == "__main__":
    unittest.main()
