"""World pass 3 round 6: VillageCavern BETA must keep the map copy's started guard."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class VillageCavernStartedTest(unittest.TestCase):
    def test_started_guard_prevents_village_rebuild(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("function Cavern.start()")
            before = src[:start]
            self.assertIn("local started = false", before, path)
            body = src[start:start + 1600]
            self.assertIn("if started then", body, path)
            self.assertIn("return", body[body.index("if started then"):body.index("if started then") + 40], path)
            self.assertIn("started = true", body, path)
            self.assertLess(body.index("if started then"), body.index('workspace:FindFirstChild("VillageCavern")'), path)
            self.assertLess(body.index("started = true"), body.index('workspace:FindFirstChild("VillageCavern")'), path)

    def test_map_place_guard_stays_map_only(self) -> None:
        self.assertIn("HG_Beta_PlaceInfo", read(MAP))
        self.assertNotIn("HG_Beta_PlaceInfo", read(BETA))


if __name__ == "__main__":
    unittest.main()
