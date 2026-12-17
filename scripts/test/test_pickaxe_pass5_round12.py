"""Pass 5 round 12: PhysicalMining takePrompt recovers when addCores errors."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round12Test(unittest.TestCase):
    def test_take_prompt_pcalls_addcores(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("takePrompt.Triggered:Connect(function(who)"):code.index("local line = string.format(\"Took")]
        self.assertIn("local okAdd, held = pcall(function()", fn)
        self.assertIn("local held = Mining.addCores(who, row)", fn)
        self.assertIn("if not okAdd then", fn)
        self.assertIn("held = nil", fn)
        self.assertIn("if not held then", fn)
        self.assertIn("taken = false", fn)


if __name__ == "__main__":
    unittest.main()
