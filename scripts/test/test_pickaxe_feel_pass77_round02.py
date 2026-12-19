"""Pickaxe feel pass 77 round 02: spawn or respawn with the tool in hand re-attaches in pcall (TEST ONLY)."""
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
class PickaxeFeelPass77Round02Test(unittest.TestCase):
    def test_round_02_spawn_reattach(self):
        c = code(CARRY)
        self.assertIn("local function attachInCharacter(character)", c)
        h = fn(c, "player.CharacterAdded:Connect(function()", "local ok, loadErr = pcall(function()")
        self.assertIn("PickaxeCarry.reset()", h)
        self.assertIn("local okSpawn = pcall(function()", h)
        self.assertIn("attachInCharacter(target)", h)
        self.assertIn("local target = player.Character", h)
        self.assertIn('warn("[Pick] carry attach on spawn failed")', h)
        self.assertLess(h.index("PickaxeCarry.reset()"), h.index("local okSpawn = pcall(function()"))
        self.assertLess(h.index("local okSpawn = pcall(function()"), h.index("attachInCharacter(target)"))
        self.assertIn('player.CharacterAdded:Connect(function()', c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
