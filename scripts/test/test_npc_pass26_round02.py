"""NPC pass 26 round 02: TalkBox startup guards the CharacterRemoving and Heartbeat connections inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass26Round02(unittest.TestCase):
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
                self.assertIn('local okRemoving = pcall(function() return player.CharacterRemoving:Connect(function()', flat, path)
                self.assertIn('local okHeartbeat = pcall(function() game:GetService("RunService").Heartbeat:Connect(watch) end)', flat, path)
                self.assertIn('player.CharacterRemoving:Connect(function()', block, path)
                self.assertIn('game:GetService("RunService").Heartbeat:Connect(watch)', block, path)


if __name__ == "__main__":
    unittest.main()
