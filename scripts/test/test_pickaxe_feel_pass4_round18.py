"""Pickaxe feel pass 4 round 18: re-equip clears stale carry state (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round18EquipCleanup(unittest.TestCase):
    def test_attach_clears_stale_attributes_and_state(self):
        c = code(CARRY)
        at = c[c.index("function PickaxeCarry.attach(tool, character)"):c.index("function PickaxeCarry.detach(tool, character)")]
        self.assertIn("clearAttributes(character, tool)", at)
        self.assertLess(at.index("if state then"), at.index("clearAttributes(character, tool)"))
        self.assertIn("land = 0,", at)
        self.assertIn("landHold = 0,", at)
        self.assertIn("wasAir = false,", at)
        self.assertIn("accel = 0,", at)
        self.assertIn("lastSpeed = nil,", at)
        self.assertIn("drop = 0,", at)
        self.assertIn("returnHold = 0,", at)
if __name__ == "__main__":
    unittest.main()
