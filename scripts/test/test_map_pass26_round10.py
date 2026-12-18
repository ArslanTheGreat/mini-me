"""Map audit pass 26 round 10: MineMap prints a fake deep tier when no seam core exists (TEST ONLY)."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server"
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server"


def pair(name: str) -> list[str]:
    return [(MAP / (name + ".luau")).read_text(encoding="utf-8"),
            (BETA / (name + ".luau")).read_text(encoding="utf-8")]


class MapPass26Round10(unittest.TestCase):
    def test_mine_map_unknown_deep(self) -> None:
        for raw in pair("MineMap"):
            start = raw[raw.index("function MineMap.start()"):]
            self.assertIn('local deepText = "unknown (no seam cores)"', start)
            self.assertIn("if #seams > 0 then", start)
            self.assertIn("deepText = string.format(\"(%.0f, %.0f, %.0f), drop %.0f studs\", sx, sy, sz, mouth.Y - sy)", start)
            self.assertIn('"[Mine] mouth at (%.0f, %.0f, %.0f), deep tier %s"', start)
            self.assertLess(start.index('local deepText = "unknown (no seam cores)"'), start.index('"[Mine] mouth at'))
            self.assertNotIn("local deep = Vector3.new(sx, sy, sz)", start)

if __name__ == "__main__":
    unittest.main()
