"""World pass 4 round 10: BETA VillageCavern lantern cage and core must not block or query."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
FLAGS = "CanCollide = false, CanQuery = false, CanTouch = false"


def line_with(src: str, needle: str) -> str:
    hits = [line for line in src.splitlines() if needle in line and "part(" in line]
    return hits[0] if hits else ""


class CavernLanternCoreFlagsTest(unittest.TestCase):
    def test_beta_lantern_cage_and_core_are_non_blocking(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            cage = line_with(src, '"Lantern cage"')
            core = line_with(src, '"Core"')
            self.assertTrue(cage, f"{label} lantern cage part missing")
            self.assertTrue(FLAGS in cage, f"{label} lantern cage needs non-blocking flags")
            self.assertTrue(core, f"{label} core part missing")
            self.assertTrue(FLAGS in core, f"{label} core needs non-blocking flags")

    def test_core_transparency_and_lantern_light_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            core = line_with(src, '"Core"')
            self.assertTrue("Transparency = 0.1" in core, f"{label} core transparency stays")
            self.assertTrue("light.Brightness" in src, f"{label} lantern light stays")


if __name__ == "__main__":
    unittest.main()
