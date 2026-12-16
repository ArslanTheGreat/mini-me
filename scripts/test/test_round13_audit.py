"""Round 13 audit guards: photo mode restores exactly what it hid and HUD keys ignore text boxes.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round13Audit(unittest.TestCase):
    def test_photo_mode_saves_and_restores_exact_state(self) -> None:
        text = read(CLIENT / "PhotoModeClient.luau")
        for phrase in ("UserInputService:GetFocusedTextBox() ~= nil",
                       'hidden[d] = { kind = "distance", distance = d.DisplayDistanceType }',
                       "d.DisplayDistanceType = record.distance",
                       "workspace.DescendantAdded:Connect",
                       "gui.ChildAdded:Connect",
                       "table.clear(watchConns)"):
            self.assertIn(phrase, text)
        self.assertNotIn("Enum.HumanoidDisplayDistanceType.Viewer", text,
                         "restore the saved display distance, not a hardcoded Viewer")
        show = text[text.index("local function show()"):text.index("local function toggle()")]
        self.assertIn("c:Disconnect()", show)

    def test_photo_mode_watches_late_billboards_and_guis(self) -> None:
        text = read(CLIENT / "PhotoModeClient.luau")
        self.assertIn("if on then\n\t\t\t\thideOne(d)\n\t\t\tend", text)
        self.assertIn("if on and g:IsA(\"ScreenGui\") and g.Enabled and not hidden[g] then", text)

    def test_ultimate_bar_guard_and_change_only_writes(self) -> None:
        text = read(CLIENT / "UltimateBar.luau")
        for phrase in ("if processed or UserInputService:GetFocusedTextBox() ~= nil then",
                       "local lastShare = nil", "if share ~= lastShare then",
                       "if family ~= lastFamily then", "if text ~= lastText then",
                       "if ready ~= lastReady then"):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
