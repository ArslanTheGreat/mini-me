"""Pickaxe feel pass 95 round 20: scope untouched files (TEST ONLY)."""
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
class PickaxeFeelPass95Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        c = code(CARRY)
        j = code(CLIENT)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertNotIn('SetAttribute("HG_RevealCardOpen"', c)
        self.assertNotIn('SetAttribute("HG_RevealCardOpen"', j)
        self.assertNotIn('SetAttribute("TalkOpen"', c)
        self.assertNotIn('SetAttribute("TalkOpen"', j)
        # Only the lane files carry pass 95 markers; protected, ride and mine files do not.
        for path in (JUICE, SERVER, PICK, CLIP, SWING, RIDE, MINE):
            self.assertNotIn("FEEL_PASS_95", raw(path), path.name)
        # Writer scan names still exist outside lane.
        cards = raw(BETA / "client/GirlCardsClient.luau")
        talk = raw(BETA / "client/TalkBox.luau")
        self.assertIn('playerGui:SetAttribute("HG_RevealCardOpen", true)', cards)
        self.assertIn('box:SetAttribute("TalkOpen", true)', talk)
        parity(self)
if __name__ == "__main__":
    unittest.main()
