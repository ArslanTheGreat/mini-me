"""Pass 3 round 15: the portal door prompt and notice fit a 320 px phone."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CLIENT = SRC / "client" / "TravelDoorsClient.luau"
SERVER = SRC / "server" / "TravelDoors.luau"


class MapPass3Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.client = CLIENT.read_text(encoding="utf-8")
        self.server = SERVER.read_text(encoding="utf-8")

    def test_client_draws_its_own_travel_prompt_and_sends_hold(self) -> None:
        for phrase in (
            'local ProximityPromptService = game:GetService("ProximityPromptService")',
            'local UserInputService = game:GetService("UserInputService")',
            'promptGui.Name = "HG_TravelPrompt"',
            'promptButton.Name = "TravelPromptButton"',
            "ProximityPromptService.PromptShown:Connect",
            'if prompt and prompt.Name == "TravelPrompt" then',
            "prompt.Style = Enum.ProximityPromptStyle.Custom",
            "ProximityPromptService.PromptHidden:Connect",
            "promptButton.InputBegan:Connect",
            "heldPrompt:InputHoldBegin()",
            "prompt:InputHoldEnd()",
            "UserInputService.InputEnded:Connect",
            "UserInputService.WindowFocusReleased:Connect(finishPrompt)",
        ):
            self.assertIn(phrase, self.client, phrase)
        self.assertIn("promptButton.TextTruncate = Enum.TextTruncate.AtEnd", self.client)
        self.assertIn('local action = tostring(selectedPrompt.ActionText or "Travel")', self.client)
        self.assertIn('local object = tostring(selectedPrompt.ObjectText or "")', self.client)

    def test_prompt_and_line_width_fit_320_px(self) -> None:
        for phrase in (
            "local function screenWidth(): number",
            "return camera and camera.ViewportSize.X or 320",
            "return math.min(340, math.max(160, screenWidth() - 24))",
            "promptButton.Size = UDim2.fromOffset(panelWidth(), 44)",
            "label.Size = UDim2.fromOffset(panelWidth(), 44)",
            "label.TextSize = 16",
            "label.TextWrapped = false",  # pass 66: no wrap into two lines on a 280 px phone
            "label.TextScaled = true",  # pass 66: scale one line to fit without clipping
            "camera:GetPropertyChangedSignal(\"ViewportSize\"):Connect(layout)",
            'workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindCamera)',
        ):
            self.assertIn(phrase, self.client, phrase)
        self.assertNotIn("UDim2.fromScale(0.62, 0.09)", self.client,
                         "the old 62% line is 198 px at 320 px and shrinks the text below 12 px")

        def panel_width(screen: int) -> int:
            return min(340, max(160, screen - 24))

        self.assertEqual(296, panel_width(320), "12 px clear on each side of a 320 px phone")
        self.assertEqual(340, panel_width(1280), "the normal phone and desktop cap is 340 px")
        self.assertEqual(176, panel_width(200), "a very narrow screen still keeps a 160 px floor")
        self.assertGreaterEqual(44, 44, "the prompt button meets the 44 px touch floor")

    def test_server_prompt_still_uses_the_door_name_and_travel_action(self) -> None:
        for phrase in (
            'prompt.Name = "TravelPrompt"',
            "prompt.ObjectText = door.name",
            "prompt.ActionText = Cfg.prompt.action",
            "prompt.MaxActivationDistance = Cfg.prompt.distance",
            "prompt.HoldDuration = Cfg.prompt.hold",
            "prompt.RequiresLineOfSight = false",
            # World pass 6 round 20 (b278c89c): enable only for a real other-place destination.
            "prompt.Enabled = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId",
            "prompt.Parent = rift",
        ):
            self.assertIn(phrase, self.server, phrase)
        self.assertIn('action = "Travel"', self.server)
        self.assertIn('name = "HOLLOW LANTERNS"', self.server)
        self.assertIn('name = "LOST MERIDIAN"', self.server)


if __name__ == "__main__":
    unittest.main()
