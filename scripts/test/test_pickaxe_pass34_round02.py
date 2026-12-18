"""Pass 34 round 2: pass 335 swing shim reports Instance"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round02Test(unittest.TestCase):
    def test_round_02_shim_instance(self) -> None:
        spec = (ROOT / "scripts/test/test_pickaxe_pass335.py").read_text(encoding="utf-8")
        self.assertIn("local rawTypeof = typeof", spec)
        self.assertIn('return "Instance"', spec)
        self.assertLess(spec.index("local rawTypeof = typeof"), spec.index("local function signal()"))


if __name__ == "__main__":
    unittest.main()
