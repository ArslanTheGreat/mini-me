"""NPC pass 31 round 12: DeepWell addDust guards walletShards fallback calls inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round12(unittest.TestCase):
    def test_round12_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.addDust'):code.index('local ok, added, balance = pcall(function()\n\t\treturn WalletModule().add(player, "shards"')]
                flat = " ".join(block.split())
                self.assertIn('local okWallet, current = pcall(walletShards, player)', flat, path)
                self.assertIn('return if okWallet and type(current) == "number" and current == current and math.abs(current) ~= math.huge then current else 0', flat, path)

if __name__ == "__main__":
    unittest.main()
