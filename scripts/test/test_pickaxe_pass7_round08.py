"""Pass 7 round 8: PhysicalMining cutPrompt recovers when payLooseCore errors."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round08Test(unittest.TestCase):
    def test_cut_prompt_pcalls_pay_loose_core(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau").read_text(encoding="utf-8"))
        fn = code[code.index("cutPrompt.Triggered:Connect(function(who)"):code.index("cutPrompt.Enabled = false")]
        self.assertIn("local okCall, cutOk, line = pcall(payLooseCore, who, row)", fn)
        self.assertIn("if not okCall then", fn)
        self.assertIn("line = tostring(cutOk)", fn)
        self.assertIn("cutOk = false", fn)
        self.assertIn("if not cutOk then", fn)
        self.assertIn("taken = false", fn)
        self.assertLess(fn.index("local okCall, cutOk, line = pcall(payLooseCore, who, row)"), fn.index("if not cutOk then"))


if __name__ == "__main__":
    unittest.main()
