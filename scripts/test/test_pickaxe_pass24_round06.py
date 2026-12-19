"""Pass 24 round 6: PickaxeSwing.measure ignores a non-finite Handle or hand CFrame."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round06Test(unittest.TestCase):
    def test_measure_refuses_non_finite_cframes(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function measure(character, state, label: string)"):code.index("function PickaxeSwing.playR6")]
        size_guard = "or math.abs(size.X) == math.huge or math.abs(size.Y) == math.huge or math.abs(size.Z) == math.huge then"
        handle_pos = "local handlePos = (handle :: BasePart).CFrame.Position"
        hand_pos = "local handPos = (hand :: BasePart).CFrame.Position"
        guard = "if handlePos.X ~= handlePos.X or handlePos.Y ~= handlePos.Y or handlePos.Z ~= handlePos.Z"
        guard2 = "or handPos.X ~= handPos.X or handPos.Y ~= handPos.Y or handPos.Z ~= handPos.Z"
        guard3 = "or math.abs(handlePos.X) == math.huge or math.abs(handlePos.Y) == math.huge or math.abs(handlePos.Z) == math.huge"
        guard4 = "or math.abs(handPos.X) == math.huge or math.abs(handPos.Y) == math.huge or math.abs(handPos.Z) == math.huge then"
        head = "local headEnd = (handle :: BasePart).CFrame * Vector3.new(-(handle :: BasePart).Size.X * 0.5, 0, 0)"
        for line in (size_guard, handle_pos, hand_pos, guard, guard2, guard3, guard4, head):
            self.assertIn(line, fn)
        self.assertLess(fn.index(size_guard), fn.index(handle_pos))
        self.assertLess(fn.index(handle_pos), fn.index(hand_pos))
        self.assertLess(fn.index(hand_pos), fn.index(guard))
        self.assertLess(fn.index(guard4), fn.index(head))
        pos = fn.index(guard)
        self.assertIn("return", fn[pos:pos + fn[pos:].index("end")])


if __name__ == "__main__":
    unittest.main()
