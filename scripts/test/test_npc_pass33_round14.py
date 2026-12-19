"""NPC pass 33 round 14: NpcTalk clickSpeak guard linesFor call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass33Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                start = code.index('if previous and previous.who and previous.who ~= model and previous.who.Parent then')
                block = code[start:code.index('remote:FireClient(player, displayName, lines)', start)]
                flat = " ".join(block.split())
                self.assertIn('local okLines, lines = pcall(function()', flat, path)
                self.assertIn('if not okLines or type(lines) ~= "table" then lines = NpcTalk.DEFAULT end', flat, path)
                self.assertIn('local lines = NpcTalk.linesFor(model.Name, model)', block, path)

if __name__ == "__main__":
    unittest.main()
