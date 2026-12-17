"""Pickaxe feel pass 1 round 6: hidden handle and non-finite CFrame/number guards (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round06CarryFiniteGuards(unittest.TestCase):
    def test_hidden_handle_and_nonfinite_values_refused(self) -> None:
        c = code(CARRY)
        self.assertIn("local function isFiniteNumber(n): boolean", c)
        self.assertIn("local function finiteCFrame(cf): boolean", c)
        self.assertIn("local function finiteVector3(v): (boolean, Vector3?)", c)
        self.assertIn("return type(n) == \"number\" and n == n and n ~= math.huge and n ~= -math.huge", c)
        self.assertIn("local okHead, rawHead = finiteVector3(PickaxeCarry.CARRY_HEAD_DIR)", c)
        self.assertIn("local headEnvelope = headAxis.Y >= 0.55 and headAxis.Z >= 0.15 and math.abs(headAxis.X) <= 0.55", c)
        self.assertIn("local ok, offset = finiteVector3(PickaxeCarry.CARRY_OFFSET)", c)
        self.assertIn("local offsetAxisValid = safeOffset.X >= -0.1 and safeOffset.X <= 1.2 and safeOffset.Y >= 0 and safeOffset.Y <= 1.6 and safeOffset.Z >= 0.1 and safeOffset.Z <= 1.4", c)

        target = c[c.index("function PickaxeCarry.targetFor"):c.index("local state = nil")]
        self.assertIn("local visT, visM = handle.Transparency, handle.LocalTransparencyModifier", target)
        self.assertIn("type(visT) ~= \"number\" or visT ~= visT", target)
        self.assertIn("math.abs(visT) == math.huge or math.abs(visM) == math.huge", target)
        self.assertIn("if visT >= 1 or visM >= 1 then", target)

        attach = c[c.index("function PickaxeCarry.attach"):c.index("function PickaxeCarry.detach")]
        self.assertIn("local visT, visM = handle.Transparency, handle.LocalTransparencyModifier", attach)
        self.assertIn("if visT >= 1 or visM >= 1 then", attach)
        self.assertIn("local rest = if finiteCFrame(attr) then attr else nil", attach)

        resolve = c[c.index("local function resolve(st)"):c.index("function PickaxeCarry.step(dt)")]
        self.assertIn("if finiteCFrame(attr) then", resolve)
        self.assertIn("elseif not finiteCFrame(st.restC0) then", resolve)
        self.assertIn("if not finiteCFrame(st.restC0) then", resolve)

        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("if not finiteCFrame(st.arm.CFrame) or not finiteCFrame(st.torso.CFrame) or not finiteCFrame(joint.C1) then", step)
        self.assertIn("if not finiteCFrame(carryC0) then", step)
        self.assertLess(step.index("finiteCFrame(st.arm.CFrame)"), step.index("local carryC0 ="))
        self.assertLess(step.index("local carryC0 ="), step.index("if not finiteCFrame(carryC0) then"))
        self.assertIn("joint.C0 = st.restC0", step)


if __name__ == "__main__":
    unittest.main()
