"""Pass 2 round 20: PickaxeSwing.measure reads the head end at -X, where the placed mesh carries the head."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SWING = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau"


class PickaxePass2Round20Test(unittest.TestCase):
    def test_measure_uses_negative_x_head_end(self) -> None:
        code = SWING.read_text(encoding="utf-8")
        start = code.index("local function measure(character, state, label: string)")
        fn = code[start:code.index("local function ", start + 10)]
        self.assertIn("local headEnd = (handle :: BasePart).CFrame * Vector3.new(-(handle :: BasePart).Size.X * 0.5, 0, 0)", fn)
        self.assertNotIn("Vector3.new((handle :: BasePart).Size.X * 0.5, 0, 0)", fn)
        self.assertIn('HG_Head', fn)


if __name__ == "__main__":
    unittest.main()
