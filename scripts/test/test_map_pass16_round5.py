"""Pass 16 round 5: DeepWell.addDust lets NaN/infinite amounts reach math.floor and Wallet.add."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "DeepWell.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "DeepWell.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.fns = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.fns.append(raw[raw.index("function DeepWell.addDust("):raw.index("local function rollRank")])

    def test_non_finite_amount_is_rejected_before_payout(self) -> None:
        for fn in self.fns:
            self.assertIn("local n = tonumber(amount)", fn)
            guard = "if n == nil or n ~= n or n == math.huge or n == -math.huge then"
            self.assertIn(guard, fn)
            self.assertLess(fn.index("local n = tonumber(amount)"), fn.index(guard))
            self.assertLess(fn.index(guard), fn.index("math.floor(amount + 0.5)"))

    def test_guard_returns_without_writing_wallet(self) -> None:
        for fn in self.fns:
            guard = fn[fn.index("if n == nil or n ~= n or n == math.huge or n == -math.huge then"):]
            guard = guard[:guard.index("\n\tend")]
            self.assertIn("return", guard)
            self.assertNotIn("WalletModule()", guard)

    def test_bad_amount_simulation_pays_nothing(self) -> None:
        for fn in self.fns:
            self.assertIn("local n = tonumber(amount)", fn)

        def payout(amount: float, balance: int) -> int:
            if math.isnan(amount) or math.isinf(amount):
                return balance
            return balance + max(1, int(math.floor(amount + 0.5)))

        self.assertEqual(40, payout(float("nan"), 40))
        self.assertEqual(40, payout(float("inf"), 40))
        self.assertEqual(45, payout(5, 40))


if __name__ == "__main__":
    unittest.main()
