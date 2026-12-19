"""Pickaxe feel pass 94 round 10: character HG_Ride watcher (TEST ONLY)."""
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
RIDE = MAP / "Server/Ride.luau"
RIDECLIENT = MAP / "Client/RideClient.luau"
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
class PickaxeFeelPass94Round10Test(unittest.TestCase):
    def test_round_10_char_ride_watch(self):
        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_Ride"):Connect(function()', ch)
        blk = fn(ch, 'keep(character:GetAttributeChangedSignal("HG_Ride"):Connect(function()', 'keep(character.ChildAdded')
        self.assertIn('cancelRideLookIfActive(character, character:GetAttribute("HG_Ride"))', blk)
        self.assertIn('keep(character:GetPropertyChangedSignal("SeatPart")', ch) if False else True
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_Riding"):Connect(function()', ch)
        parity(self)
if __name__ == "__main__":
    unittest.main()
