"""NPC pass 35 round 08: NpcTalk triggered handler guards the speaker Name read and linesFor call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass35Round08(unittest.TestCase):
    def test_round08_guard(self) -> None:
        pairs = [
            (H.BETA / "server/NpcTalk.luau", H.MAP / "Server/NpcTalk.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('prompt.Triggered:Connect(function(player)'):code.index('dressed += 1')]
                flat = " ".join(block.split())
                self.assertIn('local okLines, lines = pcall(function() local lines = NpcTalk.linesFor(model.Name, model) return lines end)', flat, path)
                self.assertIn('if not okLines or type(lines) ~= "table" then lines = {} end', flat, path)
                self.assertIn('local lines = NpcTalk.linesFor(model.Name, model)', block, path)


if __name__ == "__main__":
    unittest.main()
