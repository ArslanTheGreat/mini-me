"""Pickaxe feel pass 95 round 03: carry prompt helper (TEST ONLY)."""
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
MINE = BETA / "client/MineLifeClient.luau"
PICK = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
RIDE = MAP / "Server/Ride.luau"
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
class PickaxeFeelPass95Round03Test(unittest.TestCase):
    def test_round_03_carry_prompt_helper(self):
        c = code(CARRY)
        h = fn(c, "local function promptOpenNow(): boolean", "function PickaxeCarry.targetFor")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn('gui:GetAttribute("HG_RevealCardOpen") == true', h)
        self.assertIn('gui:FindFirstChild("HG_TalkBox", true)', h)
        self.assertIn('talk:GetAttribute("TalkOpen") == true', h)
        self.assertIn("gui == nil", h)
        # Model: card open or talk open suspends; both false allows.
        def open(card, talk):
            return card is True or talk is True
        self.assertTrue(open(True, False))
        self.assertTrue(open(False, True))
        self.assertFalse(open(False, False))
        self.assertFalse(open(None, None))
        parity(self)
if __name__ == "__main__":
    unittest.main()
