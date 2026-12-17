"""Pickaxe feel pass 1 round 4: carry cleanup on unequip, death and respawn (TEST ONLY)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
CARRY = SRC / "client" / "PickaxeCarry.luau"
CLIENT = SRC / "client" / "PickaxeClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class Round04CarryCleanup(unittest.TestCase):
    def test_unequip_death_and_respawn_clear_carry_pose(self) -> None:
        c = code(CARRY)
        self.assertIn("local function clearAttributes(character, tool)", c)
        self.assertIn('character:SetAttribute("HG_PickCarry", nil)', c)
        self.assertIn('character:SetAttribute("HG_PickCarryState", nil)', c)
        self.assertIn('tool:SetAttribute("HG_PickCarry", nil)', c)
        self.assertIn("pcall(function()", c)
        detach = c[c.index("function PickaxeCarry.detach"):c.index("function PickaxeCarry.reset")]
        self.assertIn("clearAttributes(st.character, st.tool)", detach)
        self.assertIn("clearAttributes(character, tool)", detach)
        self.assertIn("st.diedConn:Disconnect()", detach)
        self.assertIn("function PickaxeCarry.reset()", c)
        reset = c[c.index("function PickaxeCarry.reset()"):]
        self.assertIn("state = nil", reset)
        self.assertIn("clearAttributes(st.character, st.tool)", reset)
        attach = c[c.index("function PickaxeCarry.attach"):c.index("function PickaxeCarry.detach")]
        self.assertIn("hum.Died:Connect", attach)
        self.assertIn("PickaxeCarry.detach(tool, character)", attach)
        self.assertIn('player.CharacterRemoving:Connect(function()', c)
        self.assertIn("PickaxeCarry.reset()", c)
        self.assertIn('player.CharacterAdded:Connect(function()', c)

        cl = code(CLIENT)
        removed = cl[cl.index("char.ChildRemoved:Connect"):cl.index("if player.Character then")]
        self.assertIn("PickaxeCarry.detach(child, char)", removed)
        removing = cl[cl.index("player.CharacterRemoving:Connect"):cl.index('player:GetAttributeChangedSignal("BETA_Pick")')]
        self.assertIn("PickaxeCarry.reset()", removing)
        self.assertEqual(cl.count("PickaxeCarry.reset()"), 1)


if __name__ == "__main__":
    unittest.main()
