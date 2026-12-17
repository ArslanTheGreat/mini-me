"""World pass 2 round 6: travel-door prompt hold must end for touch and mouse releases."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "TravelDoorsClient.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "TravelDoorsClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TravelPromptReleaseTest(unittest.TestCase):
    def test_input_ended_matches_touch_and_mouse_types(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("UserInputService.InputEnded:Connect(function(event)")
            end = src.index("UserInputService.WindowFocusReleased", start)
            block = src[start:end]
            self.assertIn("event.UserInputType == pressEvent.UserInputType", block, path)
            self.assertIn("Enum.UserInputType.Touch", block, path)
            self.assertIn("Enum.UserInputType.MouseButton1", block, path)
            self.assertNotIn(
                "pressEvent and event.UserInputType == Enum.UserInputType.MouseButton1 and pressEvent.UserInputType == event.UserInputType",
                block,
                path,
            )
            self.assertIn("finishPrompt()", block, path)

    def test_both_copies_match_for_the_release(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
