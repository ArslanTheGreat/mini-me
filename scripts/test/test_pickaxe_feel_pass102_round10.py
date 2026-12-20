"""Pickaxe feel pass 102 round 10: removed and unequip watchers detach once and step drops a missing tool clean (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass102Round10Test(unittest.TestCase):
    def test_round_10_watchers(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        rem = block(a, "st.removedConn = character.ChildRemoved:Connect(function(child)", "st.unequipConn = tool.Unequipped:Connect(function()")
        self.assertIn("if child == tool and state == st then", rem)
        self.assertIn("PickaxeCarry.detach(tool, character)", rem)
        un = block(a, "st.unequipConn = tool.Unequipped:Connect(function()", "return state")
        self.assertIn("if state == st then", un)
        self.assertIn("PickaxeCarry.detach(tool, character)", un)
        d = block(c, "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("if st.removedConn then", d)
        self.assertIn("if st.unequipConn then", d)
        self.assertGreaterEqual(d.count(":Disconnect()"), 3)
        step = nblock(c, "function PickaxeCarry.step(dt)")
        guard = block(step, "if not character.Parent or tool.Parent ~= character then", "if tool.Enabled == false then")
        for line in ("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", "dropStrayRightGrip(st.arm, st.handle, st.tool)", "restore(st)", "writeMidSwingReset(character, wasSwing)", "clearAttributes(character, tool)", "dropDiedConn(st)", "state = nil"):
            self.assertIn(line, guard)
        parity(self)
if __name__ == "__main__":
    unittest.main()
