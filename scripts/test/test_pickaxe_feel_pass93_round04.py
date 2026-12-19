"""Pickaxe feel pass 93 round 04: targetFor refuses owner hoverboard riding (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass93Round04Test(unittest.TestCase):
    def test_round_04_target_ride(self):
        c = code(CARRY)
        target = fn(c, "function PickaxeCarry.targetFor", "local state = nil")
        self.assertIn('player ~= nil and player:GetAttribute("HG_Riding") == true', target)
        self.assertIn("if okRide and riding then", target)
        self.assertIn("return 0", target[target.index("if okRide and riding then"):])
        hover = raw(HOVER)
        self.assertIn('player:SetAttribute("HG_Riding", true)', hover)
        self.assertIn('player:SetAttribute("HG_Riding", false)', hover)
        self.assertNotIn('SetAttribute("HG_Riding"', c)
        # Model: HG_Riding true refuses target 1 -> 0; false allows 1.
        riding = True
        targetNow = 0 if riding else 1
        self.assertEqual(targetNow, 0)
        riding = False
        targetNow = 0 if riding else 1
        self.assertEqual(targetNow, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
