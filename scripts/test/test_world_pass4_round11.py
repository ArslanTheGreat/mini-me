"""World pass 4 round 11: BETA VillageCavern rail, sleeper and ore heap must not block."""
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


class CavernTimberFlagsTest(unittest.TestCase):
    def test_beta_rail_sleeper_ore_heap_are_non_blocking(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            for needle in ('"Rail"', '"Sleeper"', '"Ore heap"'):
                line = line_with(src, needle)
                self.assertTrue(line, f"{label} {needle} missing")
                self.assertTrue(FLAGS in line, f"{label} {needle} needs non-blocking flags")

    def test_ore_heap_transparency_and_cart_stay(self) -> None:
        for label, path in (("beta", BETA), ("map", MAP)):
            src = path.read_text(encoding="utf-8")
            self.assertTrue("Transparency = 0.1" in line_with(src, '"Ore heap"'), f"{label} ore heap transparency stays")
            self.assertTrue('cart.Name = "Mine cart"' in src, f"{label} mine cart stays")
            self.assertTrue("wheel.Anchored = true" in src, f"{label} cart wheels stay")


if __name__ == "__main__":
    unittest.main()
