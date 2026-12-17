"""Pass 9 round 13: PickaxeJuiceClient.clearLook guards destroyed pooled parts and labels."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round13Test(unittest.TestCase):
    def test_clear_look_guards_destroyed_pool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("local function clearLook()"):code.index("local function pickNow()")]
        self.assertIn("if p.flash.part and p.flash.part.Parent then", clear)
        self.assertGreaterEqual(clear.count("if slot.part and slot.part.Parent then"), 2)
        self.assertIn("if slot.billboard then", clear)
        self.assertLess(clear.index("if p.flash.part and p.flash.part.Parent then"), clear.index("p.flash.part.Transparency = 1"))
        self.assertLess(clear.index("if slot.billboard then"), clear.index("slot.billboard.Enabled = false"))


if __name__ == "__main__":
    unittest.main()
