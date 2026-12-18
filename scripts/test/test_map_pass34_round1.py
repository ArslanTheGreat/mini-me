"""Map audit pass 34 round 1: RusticForms.folder trusts bad name or parent (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round1(unittest.TestCase):
    def test_forms_folder_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index('local function folder(name, parent)'):raw.index('local function part(name, cf, size, colour, material, parent)')]
            self.assertIn('if type(name) ~= "string" or (parent ~= nil and typeof(parent) ~= "Instance") then', block)
            self.assertLess(block.index('if type(name) ~= "string" or (parent ~= nil and typeof(parent) ~= "Instance") then'), block.index('local base ='), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local base ='), block)


if __name__ == "__main__":
    unittest.main()
