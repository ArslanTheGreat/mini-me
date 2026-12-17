"""Pass 18 round 6: Pickaxe.grip refuses a Right Arm that is not a BasePart."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass18Round06Test(unittest.TestCase):
    def test_grip_requires_basepart_hand(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/Pickaxe.luau").read_text(encoding="utf-8"))
        grip = code[code.index("function Pickaxe.grip(tool, character)"):code.index("function Pickaxe.ungrip(tool, character)")]
        guard = 'if not hand or not hand:IsA("BasePart") or not handle or not handle:IsA("BasePart") then'
        self.assertIn('local hand = character:FindFirstChild("Right Arm")', grip)
        self.assertIn(guard, grip)
        self.assertIn("return nil", grip[grip.index(guard):])
        self.assertLess(grip.index(guard), grip.index("local c0, c1 = Pickaxe.gripFrames(handle, hand)"))


if __name__ == "__main__":
    unittest.main()
