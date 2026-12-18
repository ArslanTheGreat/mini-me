"""NPC pass 31 round 17: DeepWell pull guards p.dust walletShards write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round17(unittest.TestCase):
    def test_round17_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('return paidPull(player, DeepWell.COST'):code.index('function DeepWell.pullMany')]
                flat = " ".join(block.split())
                self.assertIn('local okDust, dustNow = pcall(walletShards, player)', flat, path)
                self.assertIn('p.dust = if okDust and type(dustNow) == "number" and dustNow == dustNow and math.abs(dustNow) ~= math.huge then dustNow else p.dust', flat, path)

if __name__ == "__main__":
    unittest.main()
