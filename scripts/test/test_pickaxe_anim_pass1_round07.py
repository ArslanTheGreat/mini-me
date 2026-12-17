"""Pickaxe feel pass 1 round 7: restore and clear on missing rig, retry bind, pose labels (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round07CarryRecovery(unittest.TestCase):
    def test_missing_rig_restore_bind_retry_and_pose_labels(self) -> None:
        c = code(CARRY)
        self.assertIn("local function restore(st)", c)
        self.assertIn("st.joint.C0 = st.restC0", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("restore(st)", step)
        self.assertIn("clearAttributes(character, tool)", step)
        self.assertIn("state = nil", step)
        self.assertIn("if not character or not tool then", step)
        self.assertIn("if not joint then", step)
        self.assertIn("if not character.Parent or tool.Parent ~= character then", step)
        self.assertIn('local pose = if weight <= 0 then "grip" elseif target == 1 and weight >= 1 then "carry" elseif target == 1 then "blend" else "swing"', step)
        self.assertIn('character:SetAttribute("HG_PickCarryState", pose)', step)

        bound = c[c.index("local function ensureBound()"):c.index("function PickaxeCarry.attach")]
        self.assertIn("local ok = pcall(function()", bound)
        self.assertIn("RunService:BindToRenderStep(PickaxeCarry.RENDER_NAME, PickaxeCarry.RENDER_PRIORITY, frame)", bound)
        self.assertIn("if not ok then", bound)
        self.assertIn("bound = false", bound)
        attach = c[c.index("function PickaxeCarry.attach"):c.index("function PickaxeCarry.detach")]
        self.assertIn("ensureBound()\n\t\treturn state", attach)
        detach = c[c.index("function PickaxeCarry.detach"):c.index("function PickaxeCarry.reset")]
        self.assertIn("restore(st)", detach)
        self.assertNotIn("HG_PickCarryState\", \"carry\")", c.replace(" ", "") if False else c)


if __name__ == "__main__":
    unittest.main()
