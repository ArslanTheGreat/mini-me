"""Round 4 audit guards: SprintBar meets the 12 px floor and the reveal skip handler is cleaned up.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
TESTS = ROOT / "scripts" / "test"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round4Audit(unittest.TestCase):
    def test_sprint_bar_text_meets_the_floor(self) -> None:
        text = read(CLIENT / "SprintBar.luau")
        self.assertNotIn("textSize = HudLayout.Font", text, "11 px HudLayout.Font is below the floor")
        found = re.search(r"textSize = ([0-9.]+),", text)
        self.assertIsNotNone(found, "SprintBar.CONFIG.textSize must be a number")
        self.assertGreaterEqual(float(found.group(1)), 12)
        width = re.search(r"labelWidth = ([0-9.]+),", text)
        self.assertIsNotNone(width)
        self.assertGreaterEqual(float(width.group(1)), 44, "widen the label for 14 px text")
        sizes = [float(value) for value in re.findall(r"TextSize = ([0-9.]+)", text)]
        if sizes:
            self.assertGreaterEqual(min(sizes), 12)
        self.assertIn("label.TextSize = CONFIG.textSize", text)

    def test_reveal_skip_connection_is_cleared_on_end(self) -> None:
        text = read(CLIENT / "GirlCardsClient.luau")
        for phrase in ("local skipConn = nil", "skipConn = UserInputService.InputBegan:Connect",
                       "skipConn:Disconnect()", "skipConn = nil"):
            self.assertIn(phrase, text)
        self.assertNotIn("local skip\n", text, "the old local skip handler leaked after auto-end")
        self.assertNotIn("skip:Disconnect()", text)
        start = text.index("local function endReveal()")
        end = text.index("playReveal = function")
        body = text[start:end]
        self.assertIn("skipConn:Disconnect()", body)
        self.assertIn("skipConn = nil", body)
        handler = text[start:]
        self.assertIn("UserInputService:GetFocusedTextBox() ~= nil", handler,
                      "reveal skip must ignore input while a text box is focused")

    def test_ui_contract_measures_sprint_bar_font(self) -> None:
        text = read(TESTS / "test_ui_contract.py")
        self.assertIn('BETA / "client" / "SprintBar.luau"', text)


if __name__ == "__main__":
    unittest.main()
