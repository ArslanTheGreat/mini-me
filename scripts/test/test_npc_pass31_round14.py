"""NPC pass 31 round 14: DeepWell paidPull guards not-allowed walletShards call inside pcall"""
import unittest

from scripts.test import npc_v794_helpers as H


class NpcPass31Round14(unittest.TestCase):
    def test_round14_guard(self) -> None:
        pairs = [
            (H.BETA / "server/DeepWell.luau", H.MAP / "Server/DeepWell.luau"),
        ]
        for beta, map_path in pairs:
            self.assertEqual(H.text(beta), H.text(map_path))
            for path in (beta, map_path):
                code = H.code_only(H.text(path))
                block = code[code.index('local function paidPull'):code.index('local ok, result = pcall(run)')]
                flat = " ".join(block.split())
                self.assertIn('local okWallet, dust = pcall(walletShards, player)', flat, path)
                self.assertIn('dust = if okWallet and type(dust) == "number" and dust == dust and math.abs(dust) ~= math.huge then dust else 0', flat, path)

if __name__ == "__main__":
    unittest.main()
