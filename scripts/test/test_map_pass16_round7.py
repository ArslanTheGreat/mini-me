"""Pass 16 round 7: SeamWalk.clamp uses unvalidated home/range, so a NaN or infinite home makes NaN steps."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamWalk.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "SeamWalk.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.raws = [p.read_text(encoding="utf-8") for p in FILES]
        self.clamps = []
        for r in self.raws:
            start = r.index("local function clamp(")
            helper = r.find("local function finite(n)", 0, start)
            self.clamps.append(r[helper if helper >= 0 else start:r.index("-- How far (x, z) is from")])

    def test_finite_guard_exists(self) -> None:
        for clamp in self.clamps:
            self.assertIn("local function finite(n)", clamp)
            self.assertIn("return type(n) == \"number\" and n == n and n ~= math.huge and n ~= -math.huge", clamp)

    def test_home_and_range_are_sanitized(self) -> None:
        for clamp in self.clamps:
            self.assertIn("if not finite(hx) then hx = 0 end", clamp)
            self.assertIn("if not finite(hz) then hz = 0 end", clamp)
            self.assertIn("if not finite(range) or range < 0 then range = 0 end", clamp)

    def test_next_and_pull_out_return_finite_points(self) -> None:
        for raw in self.raws:
            nxt = raw[raw.index("function SeamWalk.next("):raw.index("-- The nearest clear point")]
            pull = raw[raw.index("function SeamWalk.pullOut("):raw.index("return SeamWalk")]
            for block in (nxt, pull):
                self.assertIn("if not finite(hx) then hx = 0 end", block)
                self.assertIn("if not finite(range) or range < 0 then range = 0 end", block)
            self.assertIn("if not finite(need) or need < 0 then need = SeamWalk.CLEAR end", nxt)

        def clamp_sim(hx, hz, x, z, rng):
            if math.isnan(hx) or math.isinf(hx):
                hx = 0.0
            if math.isnan(hz) or math.isinf(hz):
                hz = 0.0
            if math.isnan(rng) or math.isinf(rng) or rng < 0:
                rng = 0.0
            if math.isnan(x) or math.isinf(x):
                x = hx
            if math.isnan(z) or math.isinf(z):
                z = hz
            return x, z
        x, z = clamp_sim(float("nan"), float("inf"), 1.0, 2.0, 9.0)
        self.assertEqual((1.0, 2.0), (x, z))


if __name__ == "__main__":
    unittest.main()
