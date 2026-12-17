"""Pass 14 round 8: MineAir.dust passes a NaN or infinite amount into math.floor and ParticleEmitter:Emit."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/MineAir.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.dust = self.raw[self.raw.index("function MineAir.dust("):self.raw.index("-- a landed pick")]
    def test_amount_is_sanitized(self) -> None:
        self.assertIn("local n = tonumber(amount)", self.dust)
        self.assertIn("if n == nil or n ~= n or n == math.huge or n == -math.huge then", self.dust)
        self.assertIn("n = 10", self.dust)

    def test_emit_uses_sanitized_amount(self) -> None:
        self.assertIn("slot.emitter:Emit(math.max(1, math.floor(n + 0.5)))", self.dust)
        self.assertLess(self.dust.index("n = 10"), self.dust.index("slot.emitter:Emit"))

    def test_dust_amount_simulation(self) -> None:
        self.assertIn("local n = tonumber(amount)", self.dust)
        def count(amount):
            n = amount
            if n is None or n != n or abs(n) == float("inf"):
                n = 10
            return max(1, int(n + 0.5))
        self.assertEqual(10, count(float("nan")))
        self.assertEqual(10, count(float("inf")))
        self.assertEqual(3, count(3))
        self.assertEqual(1, count(0))

if __name__ == "__main__":
    unittest.main()
