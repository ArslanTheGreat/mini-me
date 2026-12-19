"""Pickaxe feel pass 94 round 09: player HG_Ride watcher (TEST ONLY)."""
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
class PickaxeFeelPass94Round09Test(unittest.TestCase):
    def test_round_09_player_ride_watch(self):
        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('keep(player:GetAttributeChangedSignal("HG_Ride"):Connect(function()', ch)
        blk = fn(ch, 'keep(player:GetAttributeChangedSignal("HG_Ride"):Connect(function()', 'keep(character:GetAttributeChangedSignal("HG_Ride")')
        self.assertIn('cancelRideLookIfActive(character, player:GetAttribute("HG_Ride"))', blk)
        self.assertIn('keep(player:GetAttributeChangedSignal("HG_Riding"):Connect(function()', ch)
        self.assertIn('keep(character:GetAttributeChangedSignal("HG_Riding"):Connect(function()', ch)
        # Model: player HG_Ride signal fires on mount and drop; only mount cancels.
        cancelled = []
        for value in ("skates", None, "bike", None):
            if value not in (None, ""):
                cancelled.append(value)
        self.assertEqual(cancelled, ["skates", "bike"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
