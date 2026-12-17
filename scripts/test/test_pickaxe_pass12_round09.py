"""Pass 12 round 9: PickaxeCarry.step guards non-finite arm and torso CFrames."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass12Round09Test(unittest.TestCase):
    def test_step_guards_nonfinite_body_cframes(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        self.assertIn('if not finiteCFrame(st.arm.CFrame) or not finiteCFrame(st.torso.CFrame) then', fn)
        self.assertIn("joint.C0 = st.restC0", fn)
        self.assertIn('character:SetAttribute("HG_PickCarryState", "grip")', fn)
        self.assertLess(fn.index('if not finiteCFrame(st.arm.CFrame) or not finiteCFrame(st.torso.CFrame) then'), fn.index("local carryC0 = st.arm.CFrame:Inverse()"))


if __name__ == "__main__":
    unittest.main()
