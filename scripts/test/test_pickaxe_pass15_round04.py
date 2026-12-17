"""Pass 15 round 4: PickaxeCarry.step clears the carrying flag on invalid arm, torso or C1 CFrames."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round04Test(unittest.TestCase):
    def test_carry_invalid_cframe_clears_carrying(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn("st.carrying = target == 1 and weight > 0", fn)
        for header in ("if not finiteCFrame(st.arm.CFrame) or not finiteCFrame(st.torso.CFrame) then", "if not finiteCFrame(joint.C1) then"):
            self.assertIn(header, fn)
            block = fn[fn.index(header):fn.index("return", fn.index(header))]
            self.assertIn("st.carrying = false", block)
            self.assertLess(block.index("st.carrying = false"), block.index("joint.C0 = st.restC0"))


if __name__ == "__main__":
    unittest.main()
