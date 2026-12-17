"""Pickaxe feel pass 1 round 5: carry refuses invalid tool, handle, body and rig state (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeCarry.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round05CarryGuards(unittest.TestCase):
    def test_carry_guards_tool_handle_body_and_rig(self) -> None:
        c = code(CARRY)
        target = c[c.index("function PickaxeCarry.targetFor"):c.index("local state = nil")]
        self.assertIn("if tool.Enabled == false then", target)
        self.assertIn("if handle.Parent ~= tool then", target)
        self.assertIn("if not hum then", target)
        self.assertIn("local health = hum.Health", target)
        self.assertIn("if type(health) ~= \"number\" or not (health > 0) or health == math.huge or health == -math.huge then", target)
        self.assertIn("if hum.Sit == true or hum.PlatformStand == true then", target)
        self.assertIn("if hum.SeatPart ~= nil then", target)
        self.assertLess(target.index("hum.SeatPart"), target.index("PickaxeCarry.isSwinging(character)"))

        resolve = c[c.index("local function resolve(st)"):c.index("function PickaxeCarry.step(dt)")]
        self.assertIn("if handle.Parent ~= tool then", resolve)
        self.assertIn("not arm:IsA(\"BasePart\") or not torso:IsA(\"BasePart\")", resolve)
        self.assertIn("not handle or not handle:IsA(\"BasePart\")", resolve)
        self.assertIn("joint.Part1 ~= handle or joint.Part0 ~= arm", resolve)

        attach = c[c.index("function PickaxeCarry.attach"):c.index("function PickaxeCarry.detach")]
        self.assertIn("if not character or not character.Parent then", attach)
        self.assertIn("if tool.Enabled == false then", attach)
        self.assertIn("if tool.Parent ~= character then", attach)
        self.assertIn("if handle.Parent ~= tool then", attach)
        self.assertIn("if type(health) ~= \"number\" or not (health > 0) or health == math.huge or health == -math.huge then", attach)
        self.assertIn("return nil", attach)


if __name__ == "__main__":
    unittest.main()
