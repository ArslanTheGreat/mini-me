"""Pass 15 round 14: WalletLogic.add accepts a positive fraction below one, floors it to zero and returns true."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared/WalletLogic.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass15Round14(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.add = self.raw[self.raw.index("function WalletLogic.add("):self.raw.index("-- Spend a whole")]

    def test_add_uses_gain_after_floor(self) -> None:
        add = self.add
        self.assertIn("local gain = math.floor(amount)", add)
        self.assertIn("if gain <= 0 then", add)
        self.assertLess(add.index("local gain = math.floor(amount)"), add.index("wallet[kind] = (wallet[kind] or 0) + gain"))
        self.assertLess(add.index("if gain <= 0 then"), add.index("wallet[kind] = (wallet[kind] or 0) + gain"))

    def test_add_fraction_simulation_refuses_zero_gain(self) -> None:
        self.assertIn("if gain <= 0 then", self.add)
        wallet = {"shards": 3}

        def add(kind, amount):
            if kind not in wallet:
                return False, 0
            if not isinstance(amount, (int, float)) or (isinstance(amount, float) and math.isnan(amount)):
                return False, wallet[kind]
            if amount <= 0 or math.isinf(amount):
                return False, wallet[kind]
            gain = math.floor(amount)
            if gain <= 0:
                return False, wallet[kind]
            wallet[kind] += gain
            return True, wallet[kind]

        self.assertEqual((False, 3), add("shards", 0.5))
        self.assertEqual(3, wallet["shards"])
        self.assertEqual((True, 4), add("shards", 1.9))
        self.assertEqual(4, wallet["shards"])

    def test_add_simulation_keeps_whole_amounts(self) -> None:
        self.assertIn("local gain = math.floor(amount)", self.add)
        self.assertIn("gain <= 0", self.add)

        def add(balance, amount):
            if amount <= 0:
                return False, balance
            gain = math.floor(amount)
            if gain <= 0:
                return False, balance
            return True, balance + gain

        self.assertEqual((False, 5), add(5, 0.999))
        self.assertEqual((True, 7), add(5, 2.0))
        self.assertEqual((False, 5), add(5, -2))


if __name__ == "__main__":
    unittest.main()
