"""Pass 16 round 5: PickaxeSwing.playR6 refuses a rig with no Right Arm BasePart."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round05Test(unittest.TestCase):
    def test_play_refuses_missing_right_arm(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        guard = 'if not hand or not hand:IsA("BasePart") then'
        self.assertIn("local hand = handOf(character)", fn)
        self.assertIn(guard, fn)
        self.assertIn("return 0", fn[fn.index(guard):])
        self.assertIn("no Right Arm", fn[fn.index(guard):])
        self.assertLess(fn.index(guard), fn.index("if anchors[character] and shoulder:IsA(\"Motor6D\") then"))


if __name__ == "__main__":
    unittest.main()
