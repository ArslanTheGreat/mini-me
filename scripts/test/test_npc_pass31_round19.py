"""NPC pass 31 round 19: DeepWell control Seed guards walletShards return inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round19(unittest.TestCase):
    def test_round19_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('if action == "Seed" then'):code.index('if action == "State" then')]
                flat = " ".join(block.split())
                self.assertIn('local okSeedBal, seedBal = pcall(walletShards, seedWho)', flat, path)
                self.assertIn('return tostring(if okSeedBal and seedBal ~= nil then seedBal else 0)', flat, path)

if __name__ == "__main__":
    unittest.main()
