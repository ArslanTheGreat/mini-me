"""NPC pass 32 round 02: DeepWell.pullMany guards balance walletShards read inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass32Round02(unittest.TestCase):
    def test_round02_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('function DeepWell.pullMany'):code.index('local function part')]
                flat = " ".join(block.split())
                self.assertIn('local okWallet, balance = pcall(walletShards, player)', flat, path)
                self.assertIn('balance = if okWallet and type(balance) == "number" and balance == balance and math.abs(balance) ~= math.huge then balance else 0', flat, path)

if __name__ == "__main__":
    unittest.main()
