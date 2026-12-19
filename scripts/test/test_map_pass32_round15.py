"""Map audit pass 32 round 15: Wallet.add trusts a bad player or kind (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round15(unittest.TestCase):
    def test_wallet_add_guard(self) -> None:
        for raw in pair("Wallet"):
            block = raw[raw.index('function Wallet.add('):raw.index('function Wallet.spend(')]
            self.assertIn('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(kind) ~= "string" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or not player:IsA("Player") or type(kind) ~= "string" then'), block.index('local wallet = Wallet.ensure(player)'), block)
            self.assertIn('return false, 0', block)
            self.assertLess(block.index('return false, 0'), block.index('local wallet = Wallet.ensure(player)'), block)


if __name__ == "__main__":
    unittest.main()
