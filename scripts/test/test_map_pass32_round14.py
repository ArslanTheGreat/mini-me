"""Map audit pass 32 round 14: Wallet.balance trusts a bad player or kind (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round14(unittest.TestCase):
    def test_wallet_balance_guard(self) -> None:
        for raw in pair("Wallet"):
            block = raw[raw.index('function Wallet.balance('):raw.index('function Wallet.add(')]
            self.assertIn('if typeof(player) ~= "Instance" or type(kind) ~= "string" then', block)
            self.assertLess(block.index('if typeof(player) ~= "Instance" or type(kind) ~= "string" then'), block.index('return Logic.balance(Wallet.ensure(player), kind)'), block)
            self.assertIn('return 0', block)
            self.assertLess(block.index('return 0'), block.index('return Logic.balance(Wallet.ensure(player), kind)'), block)


if __name__ == "__main__":
    unittest.main()
