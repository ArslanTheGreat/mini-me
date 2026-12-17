"""Pass 17 round 18: RouteScan ray ignores CanCollide and can treat decor as walkable ground."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RouteScan.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "RouteScan.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round18(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.run = self.beta[self.beta.index("function RouteScan.run"):self.beta.index("return found, filled, report")]

    def test_route_scan_respects_collide(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.run)
        self.assertIn("params.IgnoreWater = true", self.run)
        self.assertLess(self.run.index("params.RespectCanCollide = true"), self.run.index("workspace:Raycast"))

    def test_scan_keeps_gap_share_guard(self) -> None:
        self.assertIn("FILL_SHARE_LIMIT", self.beta)
        self.assertIn("allowFill", self.run)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
