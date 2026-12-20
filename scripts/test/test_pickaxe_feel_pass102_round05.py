"""Pickaxe feel pass 102 round 05: fast two pickaxe swap detaches old state before new state starts (TEST ONLY)."""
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
class PickaxeFeelPass102Round05Test(unittest.TestCase):
    def test_round_05_attach_swap(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        c_all = c
        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn('if tool:GetAttribute("ToolId") ~= "pickaxe" then', a)
        self.assertIn("if tool.Parent ~= character then", a)
        self.assertIn("if state.tool == tool and state.character == character then", a)
        self.assertIn("keepStow = stowedNow(state) and state.character == character and not PickaxeCarry.isSwinging(character)", a)
        self.assertLess(a.index("keepStow = stowedNow(state)"), a.index("PickaxeCarry.detach(state.tool, state.character)"))
        self.assertIn("dropStrayRightGrip(state.arm, state.handle, state.tool)", a)
        self.assertLess(a.index("PickaxeCarry.detach(state.tool, state.character)"), a.index("clearAttributes(character, tool)"))
        self.assertLess(a.index("clearAttributes(character, tool)"), a.index("local st = {"))
        self.assertEqual(c_all.count("local state = nil"), 1)
        self.assertIn("state = st", a)
        parity(self)
if __name__ == "__main__":
    unittest.main()
