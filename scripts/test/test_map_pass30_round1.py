"""Map audit pass 30 round 1: ToyPalette.has reads lower on a non-string name (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass30Round1(unittest.TestCase):
    def test_has_name_string_guard(self) -> None:
        for raw in pair("ToyPalette"):
            block = raw[raw.index('local function has('):raw.index('local function step(')]
            self.assertIn('if type(name) ~= "string" then', block)
            self.assertLess(block.index('if type(name) ~= "string" then'), block.index('name:lower()'), block)


if __name__ == "__main__":
    unittest.main()
