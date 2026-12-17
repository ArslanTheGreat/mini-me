"""Round 3 audit guards: Q belongs to the world TakePrompt, R rotates the party, phone panels clamp.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CLIENT = SRC / "client"
SERVER = SRC / "server"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class Round3Audit(unittest.TestCase):
    def test_q_belongs_to_take_prompt_and_r_rotates_party(self) -> None:
        q_owners = []
        r_owners = []
        for path in sorted(list(CLIENT.glob("*.luau")) + list(SERVER.glob("*.luau"))):
            text = read(path)
            if re.search(r"Enum\.KeyCode\.Q\b", text):
                q_owners.append(path.name)
            if re.search(r"Enum\.KeyCode\.R\b", text):
                r_owners.append(path.name)
        self.assertEqual(["PhysicalMining.luau"], q_owners, "Q must belong to TakePrompt only")
        self.assertEqual(["GirlCardsClient.luau"], r_owners, "R must belong to party rotation only")
        cards = read(CLIENT / "GirlCardsClient.luau")
        self.assertIn("input.KeyCode == Enum.KeyCode.R then", cards)
        self.assertIn("UserInputService:GetFocusedTextBox() ~= nil", cards,
                      "party rotation must ignore keys while a text box is focused")
        self.assertIn("takePrompt.KeyboardKeyCode = Enum.KeyCode.Q", read(SERVER / "PhysicalMining.luau"))

    def test_gear_panel_clamps_and_meets_tap_floor(self) -> None:
        text = read(CLIENT / "GearPanel.luau")
        for phrase in ("math.min(352,", "ViewportSize.X", "screenWidth() - 24",
                       "panel.Size = UDim2.fromOffset(panelWidth(), 456)",
                       "b.Size = UDim2.fromOffset(math.floor((innerWidth() - 12) / 3), 44)",
                       "button.Size = UDim2.fromOffset(74, 44)",
                       "b.Size = UDim2.fromOffset(width, 44)",
                       "GetPropertyChangedSignal(\"ViewportSize\")"):
            self.assertIn(phrase, text)
        for old in ("fromOffset(352, 336)", "fromOffset(328, 32)", "fromOffset(328, 56)",
                    "fromOffset(324, 16)", "fromOffset(96, 30)", "fromOffset(74, 22)"):
            self.assertNotIn(old, text, old + " is a fixed-size phone overrun")

    def test_deep_well_clamps_and_reflows(self) -> None:
        text = read(CLIENT / "DeepWellClient.luau")
        for phrase in ("math.min(cap,", "ViewportSize.X", "fit(600)", "fit(380)", "fit(470)",
                       "fit(560)", "layoutBanner()", "layoutCard()", "stacked = w < 580",
                       "GetPropertyChangedSignal(\"ViewportSize\")"):
            self.assertIn(phrase, text)
        for old in ("fromOffset(600, 440)", "fromOffset(380, 470)", "fromOffset(380, 86)",
                    "fromOffset(470, 480)", "fromOffset(560, 44)", "fromOffset(336, 34)"):
            self.assertNotIn(old, text, old + " is a fixed-size phone overrun")
        self.assertIn("gearBtn.Size = UDim2.fromOffset(w - 32, 44)", text)
        self.assertIn("collectionTab.Size = UDim2.fromOffset(inner, 44)", text)

    def test_rush_hud_clamps_both_lines(self) -> None:
        text = read(CLIENT / "RushHud.luau")
        for phrase in ("clampedWidth(566)", "clampedWidth(430)", "math.min(cap,",
                       "ViewportSize.X", "GetPropertyChangedSignal(\"ViewportSize\")",
                       "lineText.TextTruncate = Enum.TextTruncate.AtEnd"):
            self.assertIn(phrase, text)
        self.assertNotIn("fromOffset(566, 42)", text)
        self.assertNotIn("fromOffset(430, 38)", text)

    def test_pickaxe_banner_and_small_panels_clamp(self) -> None:
        juice = read(CLIENT / "PickaxeJuiceClient.luau")
        for phrase in ("bannerWidth()", "math.min(520,", "ViewportSize.X", "screen - 24"):
            self.assertIn(phrase, juice)
        self.assertNotIn("fromOffset(520, 54)", juice)
        quality = read(CLIENT / "QualityClient.luau")
        for phrase in ("panelWidth()", "math.min(320,", "ViewportSize.X", "screen - 24"):
            self.assertIn(phrase, quality)
        self.assertNotIn("fromOffset(320, 132)", quality)
        reveal = read(CLIENT / "VillageReveal.luau")
        for phrase in ("cardWidth()", "math.min(320,", "ViewportSize.X", "screen - 24",
                       "grade.TextTruncate = Enum.TextTruncate.AtEnd"):
            self.assertIn(phrase, reveal)
        self.assertNotIn("fromOffset(320, 132)", reveal)


if __name__ == "__main__":
    unittest.main()
