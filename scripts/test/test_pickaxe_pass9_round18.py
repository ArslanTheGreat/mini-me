"""Pass 9 round 18: PhysicalMining takePrompt reports an addCores error separately from a full bag."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round18Test(unittest.TestCase):
    def test_take_prompt_error_vs_full(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("takePrompt.Triggered:Connect(function(who)"):code.index('local line = string.format("Took')]
        self.assertIn("local addErr = nil", fn)
        self.assertIn("local okAdd, held = pcall(function()", fn)
        self.assertIn("local held = Mining.addCores(who, row)", fn)
        self.assertIn("addErr = held", fn)
        self.assertIn("held = nil", fn)
        self.assertIn("if addErr ~= nil then", fn)
        self.assertIn("Could not take the core. Try again.", fn)
        self.assertLess(fn.index("addErr = held"), fn.index("held = nil"))
        self.assertLess(fn.index("if addErr ~= nil then"), fn.index("Bag is full ("))


if __name__ == "__main__":
    unittest.main()
