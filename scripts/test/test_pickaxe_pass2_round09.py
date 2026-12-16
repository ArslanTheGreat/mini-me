"""Pass 2 round 9: a new pickup hint cancels the previous tween first."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


class PickaxePass2Round09Test(unittest.TestCase):
    def test_pickup_hint_cancels_old_tween(self) -> None:
        code = CLIENT.read_text(encoding="utf-8")
        self.assertIn("local pickupTween", code)
        block = code[code.index("local function showPickupHint(rank: Color3)"):code.index("local hintCamera = nil")]
        self.assertIn("pickupToken += 1", block)
        self.assertIn("if pickupTween then", block)
        self.assertIn("pickupTween:Cancel()", block)
        self.assertIn("pickupTween = TweenService:Create(pickupHint", block)
        self.assertLess(block.index("pickupTween:Cancel()"), block.index("pickupTween = TweenService:Create(pickupHint"))


if __name__ == "__main__":
    unittest.main()
