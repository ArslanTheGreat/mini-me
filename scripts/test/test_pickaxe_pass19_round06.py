"""Pass 19 round 6: PickaxeSwing.measure ignores a non-BasePart Right Arm hand."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round06Test(unittest.TestCase):
    def test_measure_requires_a_basepart_hand(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        measure = code[code.index("local function measure(character, state, label: string)"):code.index("function PickaxeSwing.playR6")]
        guard = 'if not handle or not hand or not handle:IsA("BasePart") or not hand:IsA("BasePart") then'
        cast = "(hand :: BasePart).CFrame.Position"
        self.assertIn(guard, measure)
        self.assertIn("return", measure[measure.index(guard):measure.index(cast)])
        self.assertLess(measure.index(guard), measure.index(cast))


if __name__ == "__main__":
    unittest.main()
