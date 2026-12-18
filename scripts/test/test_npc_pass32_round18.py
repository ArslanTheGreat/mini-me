"""NPC pass 32 round 18: NpcTalk clickSpeak guards last[player] write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if previous and previous.who and previous.who.Parent then'):code.index('local lines = NpcTalk.linesFor(model.Name, model)')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() last[player] = { who = model, at = now } end)', flat, path)
                self.assertIn('last[player] = { who = model, at = now }', block, path)

if __name__ == "__main__":
    unittest.main()
