"""Pass 4 round 12: MineLifeClient tracks the touch that began the tap so a second touch cannot end it."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass4Round12Test(unittest.TestCase):
    def test_multi_touch_guard(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local TOUCH_TAP_SLOP = 18"):code.index('ContextActionService:BindAction("HG_Swing"')]
        self.assertIn("local touchInput = nil", fn)
        self.assertIn("touchInput = input", fn)
        self.assertIn("if touchStart and (not touchInput or input == touchInput) then", fn)
        self.assertIn("touchInput = nil", fn)
        self.assertIn("if not touchInput or input == touchInput then", fn)


if __name__ == "__main__":
    unittest.main()
