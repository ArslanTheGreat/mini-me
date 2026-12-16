"""Pass 2 round 1: pickup hint falls back to 320 px and rebinds when CurrentCamera swaps."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass2Round01Test(unittest.TestCase):
    def test_pickup_hint_fallback_and_camera_rebind(self) -> None:
        code = strip_comments(CLIENT.read_text(encoding="utf-8"))
        width = code[code.index("local function screenWidth(): number"):code.index("local pickupHint =")]
        self.assertIn("return 320", width)
        self.assertNotIn("or 1280", width)
        self.assertIn("local function bindHintCamera()", code)
        self.assertIn("hintCamera = camera", code)
        self.assertIn("hintCameraConn:Disconnect()", code)
        self.assertIn('workspace:GetPropertyChangedSignal("CurrentCamera"):Connect(bindHintCamera)', code)


if __name__ == "__main__":
    unittest.main()
