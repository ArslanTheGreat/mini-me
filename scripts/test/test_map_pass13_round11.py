"""Pass 13 round 11: MineMap.start prints a deep tier at (0, 0, 0) when no seam core is found, so the reachability line reports a drop to a made-up tier."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "MineMap.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass13Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.start = self.raw[self.raw.index("function MineMap.start()"):]

    def test_no_seam_cores_reports_unknown_deep_tier(self) -> None:
        marker = 'local deepText = "unknown (no seam cores)"'
        self.assertIn(marker, self.start)
        tail = self.start[self.start.index(marker):]
        self.assertIn("if #seams > 0 then", tail)
        self.assertLess(tail.index(marker), tail.index("if #seams > 0 then"))
        self.assertNotIn('"[Mine] mouth at (%.0f, %.0f, %.0f), deep tier at (%.0f, %.0f, %.0f), drop %.0f studs"', self.start)

    def test_real_seam_cores_keep_position_and_drop_text(self) -> None:
        self.assertIn('deepText = string.format("(%.0f, %.0f, %.0f), drop %.0f studs", deep.X, deep.Y, deep.Z, mouth.Y - deep.Y)', self.start)
        self.assertIn('"[Mine] mouth at (%.0f, %.0f, %.0f), deep tier %s"', self.start)

    def test_deep_tier_text_simulation(self) -> None:
        self.assertIn('local deepText = "unknown (no seam cores)"', self.start)
        def deep_text(seams, deep, mouth_y):
            text = "unknown (no seam cores)"
            if len(seams) > 0:
                text = "(%.0f, %.0f, %.0f), drop %.0f studs" % (deep[0], deep[1], deep[2], mouth_y - deep[1])
            return text
        self.assertEqual("unknown (no seam cores)", deep_text([], (0, 0, 0), 12))
        self.assertEqual("(4000, -113, 950), drop 125 studs", deep_text([1], (4000, -113, 950), 12))


if __name__ == "__main__":
    unittest.main()
