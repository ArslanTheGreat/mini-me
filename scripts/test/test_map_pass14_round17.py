"""Pass 14 round 17: ToyPalette.rimInteractables lacks the HollowRings skip, so it recolors shop parts on the Hollow Lanterns map while apply skips it."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/ToyPalette.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.rim = self.raw[self.raw.index("function ToyPalette.rimInteractables()"):self.raw.index("ToyPalette.apply = apply")]
    def test_rim_checks_hollow_rings(self) -> None:
        self.assertIn('if workspace:FindFirstChild("HollowRings") then', self.rim)
        self.assertLess(self.rim.index('if workspace:FindFirstChild("HollowRings") then'), self.rim.index("local rims ="))

    def test_rim_returns_zero_on_hollow_rings(self) -> None:
        self.assertIn('print("[ToyPalette] Hollow Lanterns map found: toy rims skipped")', self.rim)
        self.assertIn("return 0", self.rim)
        self.assertLess(self.rim.index('if workspace:FindFirstChild("HollowRings") then'), self.rim.index("return 0"))

    def test_rim_skip_simulation(self) -> None:
        self.assertIn('if workspace:FindFirstChild("HollowRings") then', self.rim)
        def rim(has_hollow, parts):
            if has_hollow:
                return 0, []
            return len(parts), parts
        made, changed = rim(True, ["Shopfront"])
        self.assertEqual(0, made)
        self.assertEqual([], changed)
        made, changed = rim(False, ["Shopfront"])
        self.assertEqual(1, made)
        self.assertEqual(["Shopfront"], changed)

if __name__ == "__main__":
    unittest.main()
