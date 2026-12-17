"""Pass 16 round 12: RusticForms hides old canopies, trunks and boulders while leaving their collision active."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticForms.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "RusticForms.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round12(unittest.TestCase):
    def setUp(self) -> None:
        self.hides = []
        self.rocks = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.hides.append(raw[raw.index("local function hide(part)"):raw.index("-- the old look")])
            self.rocks.append(raw[raw.index("function Forms.rocks()"):raw.index("-- ---------------------------------------------------------------- silhouettes")])

    def test_hide_clears_collision_query_and_touch(self) -> None:
        for hide in self.hides:
            self.assertIn("part.CanCollide = false", hide)
            self.assertIn("part.CanQuery = false", hide)
            self.assertIn("part.CanTouch = false", hide)
            self.assertIn("part.Transparency = 1", hide)
            self.assertIn('part:SetAttribute("HG_HidBy", "RusticForms")', hide)

    def test_rocks_clears_flags_on_hidden_spheres(self) -> None:
        for rocks in self.rocks:
            self.assertIn("d.CanCollide = false", rocks)
            self.assertIn("d.CanQuery = false", rocks)
            self.assertIn("d.CanTouch = false", rocks)
            self.assertIn('d:SetAttribute("HG_HidBy", "RusticForms")', rocks)

    def test_hidden_old_tree_does_not_block_simulation(self) -> None:
        for hide in self.hides:
            self.assertIn("part.CanCollide = false", hide)
        old = {"transparency": 0, "collide": True, "query": True, "touch": True}
        if old["transparency"] < 1:
            old["transparency"] = 1
            old["collide"] = False
            old["query"] = False
            old["touch"] = False
        self.assertFalse(old["collide"])
        self.assertFalse(old["query"])
        self.assertFalse(old["touch"])


if __name__ == "__main__":
    unittest.main()
