"""NPC pass 31 round 18: DeepWell pull guards push and saveProfile calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round18(unittest.TestCase):
    def test_round18_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('return paidPull(player, DeepWell.COST'):code.index('function DeepWell.pullMany')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() push(player) end)', flat, path)
                self.assertIn('pcall(function() saveProfile(player) end)', flat, path)

if __name__ == "__main__":
    unittest.main()
