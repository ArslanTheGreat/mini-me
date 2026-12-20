"""Pickaxe feel pass 102 round 06: juice binds only a pickaxe parented to the current character (TEST ONLY)."""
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
class PickaxeFeelPass102Round06Test(unittest.TestCase):
    def test_round_06_juice_bind(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        b = nblock(j, "local function bindTool(tool)")
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', b)
        self.assertIn("if tool.Parent ~= player.Character then", b)
        self.assertIn('if not tool:IsA("Tool") or tool:GetAttribute("ToolId") ~= "pickaxe" then', b)
        self.assertLess(b.index("if tool.Parent ~= player.Character then"), b.index("local tierNow = tierKeyOf(tool)"))
        self.assertIn("state.tool = tool", b)
        ca = block(j, "keep(character.ChildAdded:Connect(function(child)", "keep(character.ChildRemoved:Connect(function(child)")
        self.assertIn("if player.Character ~= character or child.Parent ~= character then", ca)
        self.assertIn("if state.tool ~= child then", ca)
        self.assertLess(ca.index("releaseTool()"), ca.index("bindTool(child)"))
        cr = block(j, "keep(character.ChildRemoved:Connect(function(child)", "keep(character.AncestryChanged:Connect")
        self.assertIn("if child == state.tool or (state.tool ~= nil and state.tool.Parent ~= character) then", cr)
        self.assertIn("releaseTool()", cr)
        parity(self)
if __name__ == "__main__":
    unittest.main()
