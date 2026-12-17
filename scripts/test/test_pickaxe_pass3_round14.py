"""Pass 3 round 14: mobile touch swings on a tap, not on a camera drag."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass3Round14Test(unittest.TestCase):
    def test_touch_drag_does_not_swing(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local TOUCH_TAP_SLOP = 18"):code.index("ContextActionService:BindAction(\"HG_Swing\"")]
        self.assertIn("local touchStart = nil", fn)
        self.assertIn("input.UserInputType == Enum.UserInputType.Touch", fn)
        self.assertIn("touchStart = input.Position", fn)
        self.assertIn("state == Enum.UserInputState.End", fn)
        self.assertIn("(input.Position - touchStart).Magnitude", fn)
        self.assertIn("if moved <= TOUCH_TAP_SLOP then", fn)
        self.assertIn("state == Enum.UserInputState.Cancel", fn)
        self.assertIn("touchStart = nil", fn)
        touch_begin = fn[fn.index("if input and input.UserInputType == Enum.UserInputType.Touch then"):fn.index("end\n\t\tswing()")]
        self.assertIn("return Enum.ContextActionResult.Pass", touch_begin)
        self.assertNotIn("swing()", touch_begin)
        self.assertIn("swing()", fn[fn.index("if moved <= TOUCH_TAP_SLOP then"):])


if __name__ == "__main__":
    unittest.main()
