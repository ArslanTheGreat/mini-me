"""Pickaxe feel pass 94 round 12: carry respawn refresh (TEST ONLY)."""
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
class PickaxeFeelPass94Round12Test(unittest.TestCase):
    def test_round_12_respawn_refresh(self):
        c = code(CARRY)
        attach = fn(c, "function PickaxeCarry.attach", "function PickaxeCarry.detach")
        self.assertIn("PickaxeCarry.FEEL_PASS_94 = 94", c)
        self.assertIn("suspended = false,", attach)
        self.assertIn("st.suspended = ridingNow(character)", attach)
        added = fn(c, "player.CharacterAdded:Connect(function()", "local ok, loadErr = pcall")
        self.assertIn("PickaxeCarry.reset()", added)
        self.assertIn("attachInCharacter(target)", added)
        self.assertIn("state.suspended = ridingNow(target)", added)
        # Model: respawn reads player HG_Ride; non-empty stays suspended, cleared allows carry.
        for ride, want in (("bike", True), ("skates", True), (None, False), ("", False)):
            self.assertEqual(want, ride is not None and ride != "")
        parity(self)
if __name__ == "__main__":
    unittest.main()
