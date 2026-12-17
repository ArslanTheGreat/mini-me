"""World pass 2 round 1: Deep Well pull buttons must give touch press feedback."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "DeepWellClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "DeepWellClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class DeepWellButtonFeedbackTest(unittest.TestCase):
    def test_buttons_use_touch_and_mouse_input_events(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertNotIn("MouseButton1Down", src, path)
            self.assertNotIn("MouseButton1Up", src, path)
            start = src.index("\tb.InputBegan:Connect(function(input)")
            end = src.index("\treturn b", start)
            block = src[start:end]
            self.assertIn("Enum.UserInputType.Touch", block, path)
            self.assertIn("Enum.UserInputType.MouseButton1", block, path)
            self.assertIn("b.InputEnded:Connect(function(input)", block, path)

    def test_both_copies_have_the_input_feedback(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertGreaterEqual(src.count("Enum.UserInputType.Touch"), 2, path)


if __name__ == "__main__":
    unittest.main()
