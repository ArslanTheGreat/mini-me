"""Map audit pass 32 round 1: Guide.state reads profile from a non-Instance player (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass32Round1(unittest.TestCase):
    def test_guide_state_guard(self) -> None:
        raw = (MAP / "Guide.luau").read_text(encoding="utf-8")
        block = raw[raw.index('function Guide.state('):raw.index('local function pageFloor(')]
        self.assertIn('if typeof(player) ~= "Instance" then', block)
        self.assertLess(block.index('if typeof(player) ~= "Instance" then'), block.index('local p = Save().profile(player)'), block)
        self.assertIn('return { pages = {}, shards = 0, owned = {}, chips = {} }', block)
        self.assertLess(block.index('return { pages = {}, shards = 0, owned = {}, chips = {} }'), block.index('local p = Save().profile(player)'), block)


if __name__ == "__main__":
    unittest.main()
