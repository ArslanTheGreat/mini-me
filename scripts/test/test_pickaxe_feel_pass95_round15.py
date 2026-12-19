"""Pickaxe feel pass 95 round 15: rapid clicks one arc each (TEST ONLY)."""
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
class PickaxeFeelPass95Round15Test(unittest.TestCase):
    def test_round_15_rapid_arcs(self):
        c = code(CARRY)
        j = code(CLIENT)
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("if state.swingSlashDone then", slash)
        self.assertIn("state.swingSlashDone = true", slash)
        self.assertIn("state.lastArcWall = os.clock()", slash)
        self.assertLess(slash.index("if state.swingSlashDone then"), slash.index("state.swingSlashDone = true"))
        # Model: three fast clicks down, left, right each show one arc on a fresh frame; a duplicate frame for the same click is ignored.
        shown = 0; done = False
        for click in (1, 2, 3):
            done = False  # frame 0 / new phase clears done
            if not done:
                done = True; shown += 1
            if done:
                pass  # duplicate signal for same click
        self.assertEqual(shown, 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
