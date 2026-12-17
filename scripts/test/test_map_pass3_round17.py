"""Pass 3 round 17: GearPanel and Deep Well controls use phone taps to close and reopen."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
GEAR = CLIENT / "GearPanel.luau"
DEEP = CLIENT / "DeepWellClient.luau"
BAG = CLIENT / "BagClient.luau"
HUD = CLIENT / "HudButtons.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass3Round17(unittest.TestCase):
    def setUp(self) -> None:
        self.gear = GEAR.read_text(encoding="utf-8")
        self.deep = DEEP.read_text(encoding="utf-8")
        self.bag = BAG.read_text(encoding="utf-8")
        self.hud = HUD.read_text(encoding="utf-8")

    def test_gear_panel_close_and_controls_use_activated(self) -> None:
        for phrase in (
            "close.Activated:Connect(function()",
            "panel.Visible = false",
            "tab.Activated:Connect(function()",
            "row.button.Activated:Connect(function()",
            "fitBest.Activated:Connect(function()",
            "takeOff.Activated:Connect(function()",
        ):
            self.assertIn(phrase, self.gear, phrase)
        self.assertNotIn("MouseButton1Click", self.gear)
        close = self.gear[self.gear.index("close.Activated:Connect"):self.gear.index("-- opened from the girl card")]
        self.assertIn("panel.Visible = false", close)
        open_event = self.gear[self.gear.index("local openEvent"):self.gear.index("UserInputService.InputBegan")]
        self.assertIn('openEvent.Name = "GearOpen"', open_event)
        self.assertIn("openEvent.Event:Connect", open_event)
        self.assertLess(open_event.index("refresh()"), open_event.index("panel.Visible = true"))
        self.assertIn("Position = UDim2.new(1, -rightOffset(), 0.52, 0)", open_event)

    def test_deep_well_gear_button_and_close_use_activated(self) -> None:
        for phrase in (
            "gearBtn.Activated:Connect(function()",
            "gearOpen:Fire(shownGirl)",
            "closeBtn.Activated:Connect(function()",
            "screen.Visible = false",
            "reveal.Activated:Connect(function()",
            "summary.Activated:Connect(function()",
        ):
            self.assertIn(phrase, self.deep, phrase)
        self.assertNotIn("MouseButton1Click", self.deep)
        close = self.deep[self.deep.index("closeBtn.Activated:Connect"):self.deep.index("collectionTab.Activated:Connect")]
        self.assertIn("screen.Visible = false", close)
        self.assertIn("openRemote.OnClientEvent:Connect", self.deep)
        self.assertIn("screen.Visible = true", self.deep)

    def test_bag_reopen_path_and_client_phone_controls_use_activated(self) -> None:
        self.assertIn("close.Activated:Connect(closeBag)", self.bag)
        self.assertIn("closeBottom.Activated:Connect(closeBag)", self.bag)
        self.assertIn("catcher.Activated:Connect(closeBag)", self.bag)
        self.assertIn("local function toggle()", self.bag)
        self.assertIn("_G.HG_openBag = toggle", self.bag)
        self.assertIn('field.open("Gear")', self.hud)
        for path in sorted(CLIENT.glob("*.luau")):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("MouseButton1Click", text, path.name)


if __name__ == "__main__":
    unittest.main()
