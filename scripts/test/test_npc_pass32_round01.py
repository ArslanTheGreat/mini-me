"""NPC pass 32 round 01: DeepWell.state guards walletShards read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round01(unittest.TestCase):
    def test_round01_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.state'):code.index('local function safeWhole')]
                flat = " ".join(block.split())
                self.assertIn('local okWallet, dust = pcall(walletShards, player)', flat, path)
                self.assertIn('dust = if okWallet and type(dust) == "number" and dust == dust and math.abs(dust) ~= math.huge then dust else p.dust', flat, path)
                self.assertIn('dust = dust,', block, path)

if __name__ == "__main__":
    unittest.main()
