"""NPC pass 40 round 17: DeepWell.addDust guards the miner bonus increment inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass43Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.addDust(player: Player, amount: number)'):code.index('local function rollRank')]
                flat = " ".join(block.split())
                self.assertIn('pcall(function() amount += 1 end)', flat, path)
                self.assertIn('amount += 1', block, path)
                self.assertIn('if type(miners) == "number"', block, path)


if __name__ == "__main__":
    unittest.main()
