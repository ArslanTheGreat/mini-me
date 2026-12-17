"""Pass 13 round 6: Cards.addBond accepts a NaN or infinite bond amount and writes NaN into the saved bond."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/GirlCards.luau"

@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round6(unittest.TestCase):
    def setUp(self) -> None:
        raw = SRC.read_text(encoding="utf-8")
        self.bond = raw[raw.index("function Cards.addBond("):raw.index("function Cards.meet(")]

    def test_bond_amount_is_sanitized_before_use(self) -> None:
        self.assertIn("local delta = tonumber(amount) or 0", self.bond)
        self.assertIn("if delta ~= delta or delta == math.huge or delta == -math.huge then", self.bond)
        self.assertLess(self.bond.index("if delta ~= delta"), self.bond.index("local after = "))

    def test_clamp_uses_the_sanitized_delta(self) -> None:
        self.assertIn("local after = math.clamp(before + delta, 0, bar)", self.bond)
        self.assertNotIn("math.clamp(before + (tonumber(amount) or 0)", self.bond)

    def test_nan_amount_adds_nothing_simulation(self) -> None:
        self.assertIn("delta = 0", self.bond)
        def bond(before, amount, bar=100):
            delta = amount
            if delta != delta or delta in (float("inf"), float("-inf")):
                delta = 0
            return max(0, min(bar, before + delta))
        self.assertEqual(20, bond(20, float("nan")))
        self.assertEqual(25, bond(20, 5))


if __name__ == "__main__":
    unittest.main()
