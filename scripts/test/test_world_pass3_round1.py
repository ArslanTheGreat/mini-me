"""World pass 3 round 1: HoleGrid BETA must keep the map copy's started guard."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "HoleGrid.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "HoleGrid.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class HoleGridStartedTest(unittest.TestCase):
    def test_started_guard_prevents_rebuild_on_second_start(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("local started = false", src, path)
            start = src.index("function HoleGrid.start(")
            body = src[start:]
            self.assertIn("if started then", body, path)
            self.assertIn("return", body[body.index("if started then"):body.index("if started then") + 40], path)
            self.assertLess(body.index("if started then"), body.index('workspace:FindFirstChild("HG_HoleGrid")'), path)
            self.assertIn("started = true", body, path)
            done = body.index('print(string.format("[Grid] %d holes found')
            self.assertLess(done, body.index("started = true"), path)

    def test_map_place_guard_stays_map_only(self) -> None:
        self.assertIn("HG_Beta_PlaceInfo", read(MAP))
        self.assertNotIn("HG_Beta_PlaceInfo", read(BETA))


if __name__ == "__main__":
    unittest.main()
