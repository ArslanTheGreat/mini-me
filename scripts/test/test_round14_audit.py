"""Round 14 audit guards: MineLifeClient HUD is signal-driven and the pickup hint fits the phone.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
MINE = CLIENT / "MineLifeClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round14Audit(unittest.TestCase):
    def test_health_bar_is_signal_driven(self) -> None:
        text = read(MINE)
        self.assertNotIn("RunService.RenderStepped", text)
        self.assertNotIn("RenderStepped:Connect", text)
        self.assertIn("local function drawHealth()", text)
        self.assertIn('player:GetAttributeChangedSignal("Mine_Health"):Connect(drawHealth)', text)
        self.assertIn("drawHealth()\n", text.split("player:GetAttributeChangedSignal")[-1])

    def test_pickup_hint_is_reused_and_clamped(self) -> None:
        text = read(MINE)
        self.assertIn("local pickupHint = Instance.new(\"TextLabel\")", text)
        self.assertIn("local function showPickupHint(rank: Color3)", text)
        self.assertIn("math.min(360, math.max(220, screenWidth() - 24))", text)
        self.assertIn('GetPropertyChangedSignal("ViewportSize")', text)
        self.assertIn("if pickupToken == token then", text)
        self.assertNotIn("hint:Destroy()", text, "the pickup label is no longer made and destroyed per pickup")
        pickup_start = text.index("pickup.OnClientEvent:Connect")
        pickup_end = text.index("-- Pass 135", pickup_start)
        self.assertNotIn("Instance.new", text[pickup_start:pickup_end])
        self.assertNotIn("fromOffset(360, 44)", text)


if __name__ == "__main__":
    unittest.main()
