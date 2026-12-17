"""Pass 18 round 19: RusticForms hides old trees around a busy or no-ground spot without building one."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticForms.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticForms.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_hide_only_after_a_tree_is_built(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function Forms.trees()"):source.index("-- ---------------------------------------------------------------- boulders to slabs")]
            self.assertIn("local builtHere = false", block)
            self.assertIn("builtHere = true", block)
            self.assertIn("if builtHere then", block)
            self.assertLess(block.index("builtHere = true"), block.index("if builtHere then"))
            hide_at = block.index("if builtHere then")
            self.assertLess(hide_at, block.index("for _, c in ipairs(canopies) do"))
            self.assertLess(hide_at, block.index("for _, t in ipairs(trunks) do"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
