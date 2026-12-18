"""NPC pass 32 round 03: DeepWell.pullMany guards p.dust walletShards write inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round03(unittest.TestCase):
    def test_round03_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pullMany'):code.index('local function part')]
                flat = " ".join(block.split())
                self.assertIn('local okDust, dustNow = pcall(walletShards, player)', flat, path)
                self.assertIn('p.dust = if okDust and type(dustNow) == "number" and dustNow == dustNow and math.abs(dustNow) ~= math.huge then dustNow else p.dust', flat, path)

if __name__ == "__main__":
    unittest.main()
