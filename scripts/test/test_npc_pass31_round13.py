"""NPC pass 31 round 13: DeepWell addDust guards push and saveProfile calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round13(unittest.TestCase):
    def test_round13_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('p.dust = balance'):code.index('local function rollRank')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() push(player) end)', flat, path)
                self.assertIn('pcall(function() saveProfile(player) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
