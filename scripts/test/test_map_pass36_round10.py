"""Map audit pass 36 round 10: Wallet.spend rejects bad input before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/server/Wallet.luau"
M = ROOT / "projects/hidden-gems/Server/Wallet.luau"


class MapPass36Round10(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            a = s.index('function Wallet.spend(')
            block = s[a:s.index('print(string.format("[Wallet] spend', a) + len('print(string.format("[Wallet] spend')]
            guard = 'if typeof(player) ~= "Instance" or not player:IsA("Player") or type(kind) ~= "string" then\n\t\treturn false, 0\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertLess(block.index(guard), block.index('local wallet = Wallet.ensure(player)'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
