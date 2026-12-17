"""Pass 7 round 18: MineLifeClient.clearCoreFlashes guards a destroyed pooled part."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round18Test(unittest.TestCase):
    def test_clear_core_flashes_guards_part(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MineLifeClient.luau").read_text(encoding="utf-8"))
        clear = code[code.index("local function clearCoreFlashes()"):code.index("local function popFlash(at, rank)")]
        self.assertIn("if slot.part and slot.part.Parent then", clear)
        self.assertIn("slot.part.Transparency = 1", clear)
        self.assertIn("slot.part.CFrame = CORE_PARK", clear)
        self.assertLess(clear.index("if slot.part and slot.part.Parent then"), clear.index("slot.part.Transparency = 1"))


if __name__ == "__main__":
    unittest.main()
