"""Round 2 audit guards: one owner per key, no broken middle dots, safe toast timing, quality restore.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CLIENT = SRC / "client"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round2Audit(unittest.TestCase):
    def test_no_mojibake_in_our_sources(self) -> None:
        bad = []
        for path in sorted(SRC.rglob("*.luau")):
            text = read(path)
            for index, ch in enumerate(text):
                if ch == "\u00c2" or ch == "\ufffd":
                    line = text.count("\n", 0, index) + 1
                    bad.append(f"{path.relative_to(ROOT)}:{line} has U+{ord(ch):04X}")
        self.assertEqual([], bad, "\n".join(bad))

    def test_g_and_k_have_one_owner_and_focus_guard(self) -> None:
        g_owners = []
        k_owners = []
        for path in sorted(CLIENT.glob("*.luau")):
            text = read(path)
            if "Enum.KeyCode.G" in text:
                g_owners.append(path.name)
            if "Enum.KeyCode.K" in text:
                k_owners.append(path.name)
        self.assertEqual(["QualityClient.luau"], g_owners, "G must belong to QualityClient only")
        self.assertEqual(["GearPanel.luau"], k_owners, "GearPanel moved to K")
        for name in ("QualityClient.luau", "GearPanel.luau"):
            self.assertIn("UserInputService:GetFocusedTextBox() ~= nil", read(CLIENT / name),
                          f"{name} must ignore keys while a text box is focused")

    def test_tool_input_no_longer_binds_q(self) -> None:
        text = read(CLIENT / "ToolInput.luau")
        self.assertNotIn("Enum.KeyCode.Q", text, "Q belongs to the cards party key / world prompt")
        self.assertIn("Enum.UserInputType.MouseButton2", text)
        self.assertIn("Enum.KeyCode.ButtonY", text)

    def test_toast_hide_uses_a_generation_token(self) -> None:
        text = read(CLIENT / "VillageReveal.luau")
        self.assertIn("local toastToken = 0", text)
        self.assertIn("local function hide(token: number)", text)
        self.assertIn("if token ~= toastToken or hiding then", text)
        self.assertIn("task.delay(3.4, function()", text)
        self.assertIn("hide(token)", text)
        self.assertNotIn("task.delay(3.4, hide)", text, "old untokened hide can close a newer toast")

    def test_quality_low_saves_and_restores_shadows_and_lights(self) -> None:
        text = read(CLIENT / "QualityClient.luau")
        for phrase in ("savedLights", "savedShadows", "part.CastShadow = true",
                       "light.Enabled = wasEnabled", "workspace.DescendantAdded", "table.clear(savedShadows)"):
            self.assertIn(phrase, text)
        self.assertNotIn("n > 4000", text, "the arbitrary 4,000-part cutoff was removed")
        self.assertNotIn("Lighting.GlobalShadows =", text)


if __name__ == "__main__":
    unittest.main()
