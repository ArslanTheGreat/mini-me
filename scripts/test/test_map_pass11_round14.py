"""Pass 11 round 16: MineLifeClient clears the per-swing attributes when the pattern returns to idle."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


class MapPass11Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = MINE.read_text(encoding="utf-8")
        self.publish = self.raw[self.raw.index("local function publishPattern("):self.raw.index('print("[Swing] pattern: "')]

    def else_branch(self) -> str:
        self.assertIn("if row then", self.publish)
        self.assertIn("\t\telse\n", self.publish)
        return self.publish[self.publish.index("\t\telse\n"):]

    def test_idle_publish_clears_the_swing_name_and_contact_attributes(self) -> None:
        branch = self.else_branch()
        for key in ("HG_ComboName", "HG_SwingId", "HG_ContactFrame", "HG_ContactTime"):
            self.assertIn(f'target:SetAttribute("{key}", nil)', branch, key)

    def test_idle_publish_clears_the_swing_timing_attributes(self) -> None:
        branch = self.else_branch()
        for key in ("HG_ComboHold", "HG_ComboStageFrames", "HG_ComboFollowFrame", "HG_ComboLoop"):
            self.assertIn(f'target:SetAttribute("{key}", nil)', branch, key)

    def test_idle_publish_keeps_the_pattern_attributes_and_clears_stale_swing_data(self) -> None:
        branch = self.else_branch()
        self.assertIn('target:SetAttribute("HG_SwingId", nil)', branch)
        per_swing = ("HG_ComboName", "HG_SwingId", "HG_ContactFrame", "HG_ContactTime",
                     "HG_ComboHold", "HG_ComboStageFrames", "HG_ComboFollowFrame", "HG_ComboLoop")
        keep = ("HG_ComboStage", "HG_ComboPhase", "HG_ComboBuffered", "HG_ContactFrames",
                "HG_ComboTotalFrames", "HG_ComboTotalSeconds", "HG_PatternNextStage",
                "HG_PatternResetSeconds", "HG_PatternCount", "HG_PatternResets")
        for key in per_swing:
            self.assertIn(f'target:SetAttribute("{key}", nil)', branch, key)
        for key in keep:
            self.assertNotIn(f'target:SetAttribute("{key}", nil)', branch, "pattern attribute must stay: " + key)


if __name__ == "__main__":
    unittest.main()
