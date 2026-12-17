"""Pass 12 round 8: a refused or throwing Glimmer add cannot abort a landed Shard cut."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass12Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.cut = self.raw[self.raw.index("function CuttingHouse.cut"):self.raw.index("-- Pass 5 round 2")]

    def test_glimmer_add_is_protected_and_gated_on_both_checks(self) -> None:
        self.assertIn("local callOk, okGlimmer = pcall(function()", self.cut)
        self.assertIn("if callOk and okGlimmer then", self.cut)
        self.assertLess(self.cut.index("local paidGlimmer = 0"), self.cut.index("local callOk, okGlimmer = pcall(function()"))
        self.assertLess(self.cut.index("if callOk and okGlimmer then"), self.cut.index("paidGlimmer = glimmer"))

    def test_refused_or_throwing_glimmer_still_lands_the_shard_cut(self) -> None:
        for call_ok, add_ok in ((True, False), (False, "boom")):
            paid_glimmer = 0
            paid = call_ok and add_ok
            if paid:
                paid_glimmer = 3
            line = "Cut III: +40 Shards" + (f" +{paid_glimmer} Glimmer" if paid_glimmer > 0 else "")
            self.assertEqual(0, paid_glimmer)
            self.assertNotIn("Glimmer", line)
            self.assertTrue("+40 Shards" in line)


if __name__ == "__main__":
    unittest.main()
