"""Pass 3 round 11: pickup hint is cancelled on death and respawn."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round11Test(unittest.TestCase):
    def test_pickup_hint_cleared_on_respawn(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("local function clearPickupHint()"):code.index("local hintCamera = nil")]
        self.assertIn("pickupToken += 1", clear)
        self.assertIn("pickupTween:Cancel()", clear)
        self.assertIn("pickupTween = nil", clear)
        self.assertIn("pickupHint.Visible = false", clear)
        self.assertIn("pickupHint.TextTransparency = 1", clear)
        self.assertIn("UDim2.fromScale(0.5, 0.58)", clear)
        added = code[code.index("player.CharacterAdded:Connect(function(char)"):]
        self.assertIn("clearPickupHint()", added)
        removed = code[code.index("player.CharacterRemoving:Connect(function()"):]
        self.assertIn("clearPickupHint()", removed)


if __name__ == "__main__":
    unittest.main()
