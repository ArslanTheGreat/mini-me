"""Pass 16 round 19: SeamRush.freeSpot returns tier.floor + 2 while buildVein's rock bottom sits at spot.Y - 0.4, so the rush vein floats."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamRush.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "SeamRush.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.frees = []
        self.veins = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.frees.append(raw[raw.index("local function freeSpot("):raw.index("-- ---------------------------------------------------------------- the announcement")])
            self.veins.append(raw[raw.index("local function buildVein("):raw.index("local function buildBeacon(")])

    def test_rush_spot_uses_tier_floor(self) -> None:
        for free in self.frees:
            self.assertIn("local spot = Vector3.new(x, tier.floor, z)", free)
            self.assertNotIn("tier.floor + 2", free)

    def test_vein_rock_bottom_clamps_into_floor(self) -> None:
        for vein in self.veins:
            self.assertIn('Vector3.new(7.4, 5.6, 6.2)', vein)
            self.assertIn("base * CFrame.new(0, 2.4, 0)", vein)

        def bottom(floor):
            spot_y = floor
            return spot_y + 2.4 - 5.6 / 2

        def old_bottom(floor):
            spot_y = floor + 2
            return spot_y + 2.4 - 5.6 / 2
        self.assertLessEqual(bottom(-76), -76)
        self.assertGreater(old_bottom(-76), -76)

    def test_both_copies_have_the_floor_fix(self) -> None:
        for free in self.frees:
            self.assertIn("local spot = Vector3.new(x, tier.floor, z)", free)


if __name__ == "__main__":
    unittest.main()
