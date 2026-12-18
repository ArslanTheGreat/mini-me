"""NPC pass 28 round 07: NpcTalk clickSpeak guards model Name read before linesFor"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass28Round07(unittest.TestCase):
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
                block = code[code.index('local function clickSpeak(player, model)'):code.index('local function attachClick(model)')]
                flat = " ".join(block.split())
                self.assertIn('local okModelName, modelName = pcall(function() return model.Name end)', flat, path)
                self.assertIn('if not okModelName or type(modelName) ~= "string" then modelName = NpcTalk.PROMPT end', flat, path)
                self.assertIn('local lines = NpcTalk.linesFor(modelName, model)', flat, path)

if __name__ == "__main__":
    unittest.main()
