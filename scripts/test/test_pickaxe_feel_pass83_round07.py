"""Pickaxe feel pass 83 round 07: HG_PickCarryPhone is cleared with the other carry flags and set by step (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass83Round07Test(unittest.TestCase):
    def test_round_07_attr_lifecycle(self):
        c = code(CARRY)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryTier", nil)'), cl.index('character:SetAttribute("HG_PickCarryPhone", nil)'))
        at = fn(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn("clearAttributes(character, tool)", at)
        self.assertIn("phone = false,", at)
        dt = fn(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("clearAttributes(st.character, st.tool)", dt)
        rs = fn(c, "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn("clearAttributes(current, nil)", rs)
        self.assertIn("clearAttributes(nil, child)", rs)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", st.phone == true)', s)
        self.assertIn('if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == "boolean" then', s)
        self.assertIn("st.phone = st.phone == true", s)
        # Destroy path: a removed tool parent clears carry flags before dropping state.
        self.assertIn("if not character.Parent or tool.Parent ~= character then", s)
        self.assertIn("clearAttributes(character, tool)", s)
        parity(self)
if __name__ == "__main__":
    unittest.main()
