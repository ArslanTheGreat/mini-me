"""Round 5 audit guards: ToolInput is event driven and writes only on change.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
TOOL_INPUT = CLIENT / "ToolInput.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class Round5Audit(unittest.TestCase):
    def test_tool_input_has_no_per_frame_loop(self) -> None:
        text = read(TOOL_INPUT)
        for banned in ("RunService.Heartbeat", "RunService.RenderStepped", "Heartbeat:Connect",
                       "RenderStepped:Connect", "while true do"):
            self.assertNotIn(banned, text, "ToolInput must not run a permanent frame loop: " + banned)
        self.assertNotIn("local function scan()", text, "the startup-only scan is replaced by ChildAdded")

    def test_tool_input_is_driven_by_events(self) -> None:
        text = read(TOOL_INPUT)
        for phrase in ('GetAttributeChangedSignal("LanternOn")',
                       'GetAttributeChangedSignal("SpyglassOn")',
                       'GetAttributeChangedSignal("Blocking")',
                       'GetAttributeChangedSignal("ToolId")',
                       'GetAttributeChangedSignal("BaseColour")',
                       "char.ChildAdded:Connect", "char.ChildRemoved:Connect",
                       "player.CharacterAdded:Connect(watchCharacter)",
                       "player.CharacterRemoving:Connect"):
            self.assertIn(phrase, text)

    def test_tool_views_write_only_when_changed(self) -> None:
        text = read(TOOL_INPUT)
        self.assertIn("if camera.FieldOfView ~= 24 then", text)
        self.assertIn("if handle.Color ~= wanted then", text)
        self.assertIn("if not lanternLight.Enabled or lanternLight.Brightness ~= 1.0 then", text)
        self.assertIn("function showSpyglass(onNow: boolean)", text)
        self.assertIn("local function sync()", text)
        self.assertIn("Enum.UserInputType.MouseButton2, Enum.KeyCode.ButtonY", text)
        self.assertNotIn("Enum.KeyCode.Q", text)


if __name__ == "__main__":
    unittest.main()
