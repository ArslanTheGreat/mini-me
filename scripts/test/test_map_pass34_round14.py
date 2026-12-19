"""Map audit pass 34 round 14: RusticLook.folder trusts bad name or parent (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round14(unittest.TestCase):
    def test_look_folder_guard(self) -> None:
        for raw in pair("RusticLook"):
            block = raw[raw.index('local function folder(name, parent)'):raw.index('local function part(name, cf, size, colour, material, parent, solid)')]
            self.assertIn('if type(name) ~= "string" or (parent ~= nil and typeof(parent) ~= "Instance") then', block)
            self.assertLess(block.index('if type(name) ~= "string" or (parent ~= nil and typeof(parent) ~= "Instance") then'), block.index('local f = (parent or root):FindFirstChild(name)'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local f = (parent or root):FindFirstChild(name)'), block)


if __name__ == "__main__":
    unittest.main()
