"""Pass 7 round 9: PhysicalMining.sound checks the parent before its delayed destroy."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round09Test(unittest.TestCase):
    def test_sound_cleanup_checks_parent(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sound(parent: Instance"):code.index("local CHIP_SLOTS = 15")]
        self.assertIn("if s.Parent then", fn)
        self.assertIn("s:Destroy()", fn)
        self.assertLess(fn.index("if s.Parent then"), fn.index("s:Destroy()"))


if __name__ == "__main__":
    unittest.main()
