"""NPC pass 27 round 07: NpcTalk.start guards the PlayerRemoving connection inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass27Round07(unittest.TestCase):
    def test_round07_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('local okPlayerRemoving = pcall(function() Players.PlayerRemoving:Connect(function(player)', flat, path)
                self.assertIn('last[player] = nil end)', flat, path)
                self.assertIn('Players.PlayerRemoving:Connect(function(player)', block, path)
                self.assertIn('previous.who:FindFirstChild("HG_LastLine")', block, path)


if __name__ == "__main__":
    unittest.main()
