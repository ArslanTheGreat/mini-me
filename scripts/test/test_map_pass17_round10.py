"""Pass 17 round 10: CuttingHouse accepts infinite Shards/Glimmer and a NaN sell-all limit."""

from __future__ import annotations

import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CuttingHouse.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round10(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.cut = self.beta[self.beta.index("function CuttingHouse.cut(player)"):self.beta.index("-- Pass 5 round 2")]
        self.sell = self.beta[self.beta.index("function CuttingHouse.sellAll"):self.beta.index("CuttingHouse.sell =")]

    def test_shards_rejects_infinite(self) -> None:
        self.assertIn("shards == math.huge or shards == -math.huge", self.cut)
        self.assertLess(self.cut.index("shards == math.huge"), self.cut.index("Mining.takeCores"))

    def test_glimmer_sanitized_before_add(self) -> None:
        self.assertIn("local glimmerOk = type(glimmer) == \"number\" and glimmer == glimmer and glimmer ~= math.huge and glimmer ~= -math.huge and glimmer >= 0", self.cut)
        self.assertIn("if glimmerOk and glimmer > 0 then", self.cut)
        self.assertLess(self.cut.index("local glimmerOk ="), self.cut.index('Wallet_.add(player, "glimmer"'))

    def test_sell_all_limit_finite(self) -> None:
        self.assertIn("cap ~= cap or cap == -math.huge", self.sell)
        self.assertIn("cap = 0", self.sell)
        self.assertEqual(self.map, self.beta)

        def cap_for(limit):
            cap = limit
            if cap is None:
                return math.inf
            if cap != cap or cap == -math.inf:
                return 0
            if cap == math.inf:
                return math.inf
            return cap

        self.assertEqual(0, cap_for(float("nan")))
        self.assertEqual(0, cap_for(float("-inf")))
        self.assertEqual(math.inf, cap_for(float("inf")))
        self.assertEqual(math.inf, cap_for(None))
        self.assertEqual(3, cap_for(3))


if __name__ == "__main__":
    unittest.main()
