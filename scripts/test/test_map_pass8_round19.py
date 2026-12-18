"""Pass 8 round 19: the RushHud carry line no longer overlaps the GuidanceHud field guide button."""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
RUSH = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "RushHud.luau"
GUIDE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidanceHud.luau"


class MapPass8Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.rush = RUSH.read_text(encoding="utf-8")
        self.guide = GUIDE.read_text(encoding="utf-8")

    def test_carry_line_starts_below_the_guide_button(self) -> None:
        carry_y = int(re.search(r"carry\.Position = UDim2\.fromOffset\(12, (\d+)\)", self.rush).group(1))
        guide_y = int(re.search(r"guideButton\.Position = UDim2\.fromOffset\(12, (\d+)\)", self.guide).group(1))
        self.assertIn("guideButton.Size = UDim2.fromOffset(150, 32)", self.guide)
        self.assertGreaterEqual(carry_y, guide_y + 32, "carry line overlaps the guide button")

    def test_carry_line_stays_above_the_bottom_bar_and_below_the_announcement(self) -> None:
        carry_y = int(re.search(r"carry\.Position = UDim2\.fromOffset\(12, (\d+)\)", self.rush).group(1))
        line_y = int(re.search(r"line\.Position = UDim2\.fromOffset\(12, (\d+)\)", self.rush).group(1))
        self.assertGreaterEqual(carry_y, line_y + 42)
        self.assertIn("carry.Size = UDim2.fromOffset(clampedWidth(430), 38)", self.rush)
        self.assertLessEqual(carry_y + 38, 568 - 6 - 44)

    def test_old_overlapping_y_is_gone(self) -> None:
        self.assertNotIn("carry.Position = UDim2.fromOffset(12, 350)", self.rush)
        # Walk-around pass 3 of 3 moved the carry line to y 400 (announcement line moved to y 352
        # so it clears the quest panel and FIELD GUIDE button at y 314..346).
        self.assertEqual(1, self.rush.count("carry.Position = UDim2.fromOffset(12, 400)"))


if __name__ == "__main__":
    unittest.main()
