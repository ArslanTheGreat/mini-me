"""Pass 9 round 3: a touch that starts on an open HUD panel is not a swing tap."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round03Test(unittest.TestCase):
    def test_edge_menu_guard_on_touch_begin(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local TOUCH_TAP_SLOP = 18"):code.index('ContextActionService:BindAction("HG_Swing"')]
        begin = fn[fn.index("if input and input.UserInputType == Enum.UserInputType.Touch then"):fn.index("end\n\t\tswing()")]
        self.assertIn("if edgeMenuOpen() then", begin)
        self.assertIn("touchStart = nil", begin)
        self.assertIn("touchInput = nil", begin)
        self.assertIn("return Enum.ContextActionResult.Pass", begin)
        self.assertLess(begin.index("if edgeMenuOpen() then"), begin.index("touchStart = input.Position"))
        self.assertNotIn("swing()", begin)


if __name__ == "__main__":
    unittest.main()
