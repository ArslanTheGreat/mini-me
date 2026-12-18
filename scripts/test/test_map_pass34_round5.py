"""Map audit pass 34 round 5: RusticForms.groundUnder casts a ray with bad coords or folder (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass34Round5(unittest.TestCase):
    def test_forms_ground_under_guard(self) -> None:
        for raw in pair("RusticForms"):
            block = raw[raw.index('local function groundUnder(x, z, treeFolder)'):raw.index('-- A spot a tree already stands on is not built twice.')]
            self.assertIn('if type(x) ~= "number" or type(z) ~= "number" or typeof(treeFolder) ~= "Instance"', block)
            self.assertLess(block.index('if type(x) ~= "number" or type(z) ~= "number" or typeof(treeFolder) ~= "Instance"'), block.index('local params = RaycastParams.new()'), block)
            self.assertIn('return nil', block)
            self.assertLess(block.index('return nil'), block.index('local params = RaycastParams.new()'), block)


if __name__ == "__main__":
    unittest.main()
