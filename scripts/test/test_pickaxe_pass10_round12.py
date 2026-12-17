"""Pass 10 round 12: PickaxeJuiceClient clearLook guards a destroyed pooled number billboard."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass10Round12Test(unittest.TestCase):
    def test_clear_look_guards_billboard_parent(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("local function clearLook()"):code.index("local function profileNow()")]
        self.assertIn("if slot.billboard then", clear)
        self.assertIn("if slot.billboard.Parent then", clear)
        self.assertLess(clear.index("if slot.billboard then"), clear.index("if slot.billboard.Parent then"))
        self.assertLess(clear.index("if slot.billboard.Parent then"), clear.index("slot.billboard.Enabled = false"))


if __name__ == "__main__":
    unittest.main()
