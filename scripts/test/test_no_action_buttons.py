"""Pass 110: no swing, sprint or board button on screen, and the swing still has one input path."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
MINE = CLIENT / "MineLifeClient.luau"


class NoActionButtons(unittest.TestCase):
    def test_checker_passes(self) -> None:
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "check_hud_buttons.py")],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS", result.stdout)

    def test_swing_pad_is_gone(self) -> None:
        text = MINE.read_text(encoding="utf-8")
        self.assertNotIn("SwingPad", text, "the SwingPad button must not exist")
        # a log line may say [Swing]; a button label may not be "Swing"
        self.assertIsNone(re.search(r'\.Text\s*=\s*"Swing"', text), "no button may carry the text Swing")

    def test_one_binding_covers_mouse_touch_f_and_gamepad(self) -> None:
        text = MINE.read_text(encoding="utf-8")
        bind = re.search(r'BindAction\("HG_Swing".*?\)\n', text, re.S)
        self.assertIsNotNone(bind, "HG_Swing must be bound with ContextActionService")
        block = bind.group(0)
        for token in ("MouseButton1", "Touch", "KeyCode.F", "ButtonX"):
            self.assertIn(token, block, f"HG_Swing must include {token}")

    def test_tool_activated_is_still_the_second_trigger(self) -> None:
        text = MINE.read_text(encoding="utf-8")
        self.assertIn("Activated:Connect", text, "Tool.Activated must stay as the second desktop trigger")

    def test_no_client_file_creates_a_banned_button(self) -> None:
        for path in CLIENT.glob("*.luau"):
            text = path.read_text(encoding="utf-8").lower()
            for word in ("swingpad", "sprintbutton", "boardbutton"):
                self.assertNotIn(word, text, f"{path.name} still creates {word}")


if __name__ == "__main__":
    unittest.main()
