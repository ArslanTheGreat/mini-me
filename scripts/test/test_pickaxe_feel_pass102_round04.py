"""Pickaxe feel pass 102 round 04: carry clears every other pickaxe so only the equipped tool may carry (TEST ONLY)."""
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
class PickaxeFeelPass102Round04Test(unittest.TestCase):
    def test_round_04_attach_other(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        h = nblock(c, "local function clearOtherPickaxes(character, keepTool)")
        self.assertIn('for _, container in ipairs({ character, pack }) do', h)
        self.assertIn('child ~= keepTool and child:IsA("Tool")', h)
        self.assertIn('child:GetAttribute("ToolId") == "pickaxe"', h)
        self.assertIn("clearAttributes(nil, child)", h)
        a = block(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertGreaterEqual(a.count("clearOtherPickaxes(character, tool)"), 2)
        self.assertLess(a.index("noteTierChange(state, character, tool, tierKeyFor(tool))"), a.index("clearOtherPickaxes(character, tool)"))
        self.assertLess(a.index("clearOtherPickaxes(character, tool)", a.index("local keepStow = false")), a.index("clearAttributes(character, tool)"))
        self.assertIn('local pack = player:FindFirstChildOfClass("Backpack")', a)
        self.assertIn("clearAttributes(nil, child)", a)
        parity(self)
if __name__ == "__main__":
    unittest.main()
