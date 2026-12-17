"""Pickaxe feel pass 4 round 19: detach and reset clear every pass 4 carry attribute (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19DetachCleanup(unittest.TestCase):
    def test_clear_attributes_covers_pass4_attrs(self):
        c = code(CARRY)
        cl = c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")]
        for attr in ("HG_PickCarryLand", "HG_PickCarryAccel", "HG_PickCarryDrop"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', cl)
        self.assertIn("character:SetAttribute(\"HG_PickCarryDrop\", nil)", cl)
        de = c[c.index("function PickaxeCarry.detach(tool, character)"):c.index("function PickaxeCarry.reset()")]
        self.assertIn("clearAttributes(st.character, st.tool)", de)
        rc = c[c.index("function PickaxeCarry.reset()"):c.index("player.CharacterRemoving:Connect")]
        self.assertIn("clearAttributes(st.character, st.tool)", rc)
        self.assertNotIn("HG_PickCarryDrop", c[c.index("print(\"[Pick] carry ready"):])
if __name__ == "__main__":
    unittest.main()
