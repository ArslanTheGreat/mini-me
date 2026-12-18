"""NPC pass 28 round 08: NpcTalk MouseClick handler guards clickSpeak inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code
                flat = " ".join(block.split())
                self.assertIn('detector.MouseClick:Connect(function(player) pcall(function() clickSpeak(player, model) end) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
