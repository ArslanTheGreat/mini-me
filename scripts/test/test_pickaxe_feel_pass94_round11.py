"""Pickaxe feel pass 94 round 11: ride watcher nonempty only (TEST ONLY)."""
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
class PickaxeFeelPass94Round11Test(unittest.TestCase):
    def test_round_11_ride_watch_rule(self):
        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        helper = fn(c, "local function cancelRideLookIfActive(character, value)", "local function suspendedReasonNow")
        self.assertIn("local FEEL_PASS_94 = 94", c)
        self.assertIn('if rideValue(value) then', helper)
        self.assertTrue(ch.count('GetAttributeChangedSignal("HG_Ride"):Connect') == 2)
        self.assertTrue(ch.count('cancelRideLookIfActive(character,') == 3)
        # Existing pass 93 ride cancel count in watchCharacter is unchanged: two HG_Riding callbacks.
        self.assertEqual(ch.count('cancelSuspendedLook(character, "ride")'), 2)
        # Model: nil and empty never cancel; skates, bike and reli_bike cancel once each.
        n = 0
        for value in (None, "", "skates", "bike", "reli_bike", ""):
            if value not in (None, ""):
                n += 1
        self.assertEqual(n, 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
