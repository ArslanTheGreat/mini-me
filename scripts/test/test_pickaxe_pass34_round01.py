"""Pass 34 round 1: pass 335 harness LocalTransparencyModifier and Instance identity"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round01Test(unittest.TestCase):
    def test_round_01_shim_visibility(self) -> None:
        spec = (ROOT / "scripts/test/test_bare_hands.py").read_text(encoding="utf-8")
        self.assertIn("LocalTransparencyModifier = 0,", spec)
        self.assertIn("Transparency = 0,", spec)
        self.assertIn('if rawget(v, "ClassName") ~= nil then return "Instance" end', spec)
        self.assertIn('ClassName = "Player",', spec)
        self.assertNotIn("This seam needs a Guild pick.", spec)
        self.assertIn("This seam needs a Stone Pickaxe.", spec)
        p335 = (ROOT / "scripts/test/test_pickaxe_pass335.py").read_text(encoding="utf-8")
        self.assertNotIn("This seam needs a Guild pick.", p335)
        self.assertIn("This seam needs a Stone Pickaxe.", p335)


if __name__ == "__main__":
    unittest.main()
