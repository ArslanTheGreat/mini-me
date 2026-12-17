"""Pass 15 round 3: PickaxeCarry.step refuses a non-finite carry C0 product."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round03Test(unittest.TestCase):
    def test_carry_c0_finite_fallback(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeCarry.step"):code.index("local bound = false")]
        line = "local carryC0 = st.arm.CFrame:Inverse() * st.torso.CFrame * PickaxeCarry.carryHandleCFrame() * joint.C1"
        guard = "if not finiteCFrame(carryC0) then"
        self.assertIn(line, fn)
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index("joint.C0 = st.restC0:Lerp(carryC0, eased)")]
        for expected in ("st.weight = 0", "st.carrying = false", "joint.C0 = st.restC0", 'character:SetAttribute("HG_PickCarry", 0)', 'character:SetAttribute("HG_PickCarryState", "grip")', "return"):
            self.assertIn(expected, block)
        self.assertLess(fn.index(line), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("joint.C0 = st.restC0:Lerp(carryC0, eased)"))


if __name__ == "__main__":
    unittest.main()
