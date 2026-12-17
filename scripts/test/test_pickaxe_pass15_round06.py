"""Pass 15 round 6: PickaxeSwing.playR6 refuses a non-finite shoulder or root C0."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round06Test(unittest.TestCase):
    def test_play_refuses_non_finite_joint_c0(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function finiteJointC0(cf): boolean"):code.index("local function handOf(character)")]
        self.assertIn("if finiteCFrame(cf) then\n\t\treturn true\n\tend", helper)
        self.assertIn("if type(cf) ~= \"table\" or not cf.Position then", helper)
        self.assertIn("math.abs(n) == math.huge", helper)
        self.assertLess(code.index("local function finiteJointC0(cf): boolean"), code.index("function PickaxeSwing.playR6"))
        fn = code[code.index("function PickaxeSwing.playR6"):code.index("function PickaxeSwing.play(character")]
        sg = 'if not shoulder:IsA("Motor6D") or not finiteJointC0(shoulder.C0) then'
        rg = 'if rootJoint and (not rootJoint:IsA("Motor6D") or not finiteJointC0(rootJoint.C0)) then'
        self.assertIn(sg, fn)
        self.assertIn(rg, fn)
        self.assertIn("return 0", fn[fn.index(sg):])
        self.assertIn("return 0", fn[fn.index(rg):])
        self.assertIn('rootBaseC0 = if rootJoint and rootJoint:IsA("Motor6D") then rootJoint.C0 else nil', fn)
        self.assertLess(fn.index("if active[character] then"), fn.index(sg))
        self.assertLess(fn.index(sg), fn.index("if anchors[character] and shoulder:IsA(\"Motor6D\") then"))
        self.assertLess(fn.index(sg), fn.index(rg))
        self.assertLess(fn.index(rg), fn.index('character:SetAttribute("HG_SwingDone", false)'))


if __name__ == "__main__":
    unittest.main()
