"""Pass 20 round 13: SeamRush.freeSpot trusts non-finite generated tier values into a NaN rush spot."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_tier_fields_and_generated_spot_are_finite(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function freeSpot("):source.index("-- ---------------------------------------------------------------- the announcement")]
            self.assertIn("local function finite(value)", block)
            self.assertIn("if not finite(tier.width) or not finite(tier.z0) or not finite(tier.z1) or not finite(tier.floor)", block)
            self.assertIn("or tier.width <= 10 or tier.z1 <= tier.z0 then", block)
            self.assertIn("local spot = Vector3.new(x, tier.floor, z)", block)
            self.assertIn("if not (finite(spot.X) and finite(spot.Y) and finite(spot.Z)) then", block)
            self.assertIn("continue", block)
            self.assertGreater(block.index("if not (finite(spot.X)"), block.index("local spot = Vector3.new(x, tier.floor, z)"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
