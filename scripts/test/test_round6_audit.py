"""Round 6 audit guards: RushHud is attribute driven and only writes changed values.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
RUSH = CLIENT / "RushHud.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class Round6Audit(unittest.TestCase):
    def test_rush_hud_has_no_render_step_and_uses_attribute_signals(self) -> None:
        text = read(RUSH)
        for banned in ("RunService.RenderStepped", "RenderStepped:Connect", "Heartbeat:Connect"):
            self.assertNotIn(banned, text)
        self.assertNotIn('game:GetService("RunService")', text)
        for name in ("Rush_Open", "Rush_Left", "Rush_Name", "Rush_Carry", "Rush_CarryText"):
            self.assertIn(name, text)
        self.assertIn('player:GetAttributeChangedSignal(name):Connect(refresh)', text)
        self.assertIn("local function refresh()", text)

    def test_rush_hud_writes_only_when_values_change(self) -> None:
        text = read(RUSH)
        for phrase in ("if text ~= lastLine then", "if colour ~= lastSpark then",
                       "local showCarry = hasCore and not blocked", "if showCarry ~= lastCarry then", "if text ~= lastCarryText then",
                       "if nowOpen ~= open then", "if open then\n\t\t\tdrawLine()\n\t\tend"):
            self.assertIn(phrase, text)
        self.assertIn("task.wait(0.25)", text, "the bounded 4 Hz tick runs only while open")


if __name__ == "__main__":
    unittest.main()
