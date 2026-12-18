"""Map audit pass 26 round 11: GreatTreeRoute boot require crashes when TreeRoute is missing (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round11(unittest.TestCase):
    def test_tree_route_require_pcall(self) -> None:
        for raw in pair("GreatTreeRoute"):
            self.assertIn("local okTree, TreeRouteModule = pcall(function()", raw)
            self.assertIn("local TreeRoute = if okTree and type(TreeRouteModule) == \"table\" then TreeRouteModule else { stops = {} }", raw)
            self.assertNotIn('local TreeRoute = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("TreeRoute"))', raw)

if __name__ == "__main__":
    unittest.main()
