"""Map audit pass 26 round 13: RouteScan.run treats truthy fill and decor as walkable (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round13(unittest.TestCase):
    def test_route_scan_strict_fill_params(self) -> None:
        for raw in pair("RouteScan"):
            run = raw[raw.index("function RouteScan.run"):]
            self.assertIn("if fill ~= true then", run)
            self.assertIn("params.RespectCanCollide = true", run)
            self.assertIn("params.IgnoreWater = true", run)
            self.assertLess(run.index("params.RespectCanCollide = true"), run.index("workspace:Raycast"))

if __name__ == "__main__":
    unittest.main()
