"""Map audit pass 32 round 2: Guide.buy reads profile from a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round2(unittest.TestCase):
    def test_guide_buy_guard(self) -> None:
        raw = (MAP / "Guide.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Guide.buy('):raw.index('-- The free first girl')]
        self.assertIn('if typeof(player) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('floor = pageFloor(floor)'), block)
        self.assertIn('return { pages = {}, shards = 0, owned = {}, chips = {} }, "Player missing"', block)
        self.assertLess(block.index('return { pages = {}, shards = 0, owned = {}, chips = {} }, "Player missing"'), block.index('floor = pageFloor(floor)'), block)


if __name__ == "__main__":
    unittest.main()
