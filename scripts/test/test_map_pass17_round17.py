"""Pass 17 round 17: Claim.scanSpots ray and tall-part check ignore CanCollide."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Claim.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Claim.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.scan = self.beta[self.beta.index("local function scanSpots"):self.beta.index("-- ---------------------------------------------------------------- one plot")]

    def test_scan_spots_respects_collide(self) -> None:
        self.assertIn("rp.RespectCanCollide = true", self.scan)
        self.assertIn("rp.IgnoreWater = true", self.scan)
        self.assertLess(self.scan.index("rp.RespectCanCollide = true"), self.scan.index("workspace:Raycast"))

    def test_tall_filter_requires_collide(self) -> None:
        self.assertIn('other:IsA("BasePart") and other.CanCollide and other.Size.Y > 2', self.scan)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
