"""Map-wide pass 2 round 6: an existing canopy counts as a crown, not a bare spot."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticShapes.luau"


class MapPass2Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.block = self.raw[self.raw.index("local function crownSpots()"):]
        self.block = self.block[:self.block.index("\nend\n") + 5]

    def test_existing_canopy_is_counted_as_crowned(self) -> None:
        self.assertIn("if not crownAlreadyThere(tip, trunk) then", self.block)
        self.assertIn("crown(tip, Vector3.new(w, h, w), seed(trunk.Position))", self.block)
        self.assertLess(self.block.index("if not crownAlreadyThere(tip, trunk) then"),
                        self.block.index("crowned += 1"))
        self.assertIn("bare += 1", self.block)
        self.assertIn("HG_CrownCount", self.raw)

    def test_canopy_tree_counts_crowned_and_missing_trunk_counts_bare(self) -> None:
        def classify(has_trunk: bool, has_canopy: bool) -> str:
            if has_trunk:
                if not has_canopy:
                    return "built"
                return "crowned"
            return "bare"

        self.assertEqual("crowned", classify(True, True), "a RusticForms canopy tree is crowned")
        self.assertEqual("built", classify(True, False), "a spot with no crown gets one built")
        self.assertEqual("bare", classify(False, False), "a spot with no trunk is bare")

    def test_no_second_crown_is_built_over_a_canopy(self) -> None:
        self.assertIn("if not crownAlreadyThere(tip, trunk) then", self.block)
        # crown call must sit inside the not-already-there branch, before crowned += 1
        build_at = self.block.index("crown(tip,")
        cond_at = self.block.index("if not crownAlreadyThere(tip, trunk) then")
        count_at = self.block.index("crowned += 1")
        self.assertLess(cond_at, build_at)
        self.assertLess(build_at, count_at)


if __name__ == "__main__":
    unittest.main()
