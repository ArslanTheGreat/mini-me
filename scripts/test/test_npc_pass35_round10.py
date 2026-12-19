"""NPC pass 35 round 10: NpcTalk clickSpeak guards linesFor call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round10(unittest.TestCase):
    def test_round10_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function clickSpeak'):code.index('local function attachClick')]
                flat = " ".join(block.split())
                self.assertIn('local okLines, lines = pcall(function() local lines = NpcTalk.linesFor(modelName, model) return lines end)', flat, path)
                self.assertIn('if not okLines or type(lines) ~= "table" then lines = NpcTalk.DEFAULT end', flat, path)
                self.assertIn('local lines = NpcTalk.linesFor(modelName, model)', flat, path)

if __name__ == "__main__":
    unittest.main()
