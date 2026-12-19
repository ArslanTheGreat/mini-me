"""Pickaxe feel pass 77 round 03: first spawn shares the spawn attach helper (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass77Round03Test(unittest.TestCase):
    def test_round_03_first_spawn_attach(self):
        c = code(CARRY)
        helper = fn(c, "local function attachInCharacter(character)", "player.CharacterRemoving:Connect")
        self.assertIn('if character == nil or typeof(character) ~= "Instance" then', helper)
        self.assertIn("local children = character:GetChildren()", helper)
        self.assertIn('if child:IsA("Tool") and child:GetAttribute("ToolId") == "pickaxe" then', helper)
        self.assertIn("PickaxeCarry.attach(child, character)", helper)
        load = c[c.index("local ok, loadErr = pcall(function()"):c.index('print("[Pick] carry ready:')]
        self.assertIn("attachInCharacter(char)", load)
        self.assertLess(load.index("local char = player.Character"), load.index("attachInCharacter(char)"))
        self.assertLess(c.index("local function attachInCharacter(character)"), c.index("local ok, loadErr = pcall(function()"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
