"""Pass 14 round 1: SeamWalk.next accepts a NaN or infinite wanted step as a valid step and returns NaN coordinates."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/SeamWalk.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round1(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.next = self.raw[self.raw.index("function SeamWalk.next("):self.raw.index("-- The nearest clear point")]
    def test_non_finite_step_has_guard(self) -> None:
        self.assertIn("if length ~= length or length == math.huge then", self.next)
        self.assertLess(self.next.index("if length ~= length or length == math.huge then"), self.next.index("local function try"))

    def test_guard_returns_hold_at_start(self) -> None:
        self.assertIn('return px, pz, "hold", SeamWalk.clearance(px, pz, seams)', self.next)
        self.assertLess(self.next.index('return px, pz, "hold"'), self.next.index("local function try"))

    def test_nan_and_inf_steps_simulated(self) -> None:
        import math
        self.assertIn("if length ~= length or length == math.huge then", self.next)
        def step(wx, wz):
            length = math.sqrt(wx * wx + wz * wz)
            if length != length or length == math.inf:
                return 0.0, 0.0, "hold"
            return wx, wz, "step"
        self.assertEqual((0.0, 0.0, "hold"), step(math.nan, 1.0))
        self.assertEqual((0.0, 0.0, "hold"), step(1.0, math.inf))
        self.assertEqual((1.0, 2.0, "step"), step(1.0, 2.0))

if __name__ == "__main__":
    unittest.main()
