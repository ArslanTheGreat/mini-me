"""Pass 18 round 20: RusticForms hides collidable cliff spheres and removes supporting rock."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticForms.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RusticForms.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round20(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.beta_rocks = self.beta[self.beta.index("function Forms.rocks()"):self.beta.index("-- ---------------------------------------------------------------- silhouettes")]
        self.map_rocks = self.map[self.map.index("function Forms.rocks()"):self.map.index("-- ---------------------------------------------------------------- silhouettes")]

    def test_collidable_spheres_are_not_hidden(self) -> None:
        for block in (self.beta_rocks, self.map_rocks):
            self.assertIn('d:IsA("Part") and d.Shape == Enum.PartType.Ball and d.Size.X > 10 and not d.CanCollide', block)
            self.assertIn("only decorative spheres are broken", block)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
