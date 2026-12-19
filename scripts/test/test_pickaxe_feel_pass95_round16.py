"""Pickaxe feel pass 95 round 16: late hit no second arc (TEST ONLY)."""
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
class PickaxeFeelPass95Round16Test(unittest.TestCase):
    def test_round_16_late_hit(self):
        c = code(CARRY)
        j = code(CLIENT)
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        imp = fn(j, "local function onImpact", "local function bindTool")
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        self.assertIn("state.lastArcWall = os.clock()", slash)
        fb = fn(imp, "if not state.swingSlashDone then", 'runFx("sparks"')
        self.assertIn('local lateArc = type(state.lastArcWall) == "number" and (now - state.lastArcWall) <= 0.45', fb)
        self.assertIn("if not lateArc then", fb)
        self.assertIn('runFx("slash", slash, at, colour)', fb)
        self.assertIn("state.swingSlashDone = true", fb)
        self.assertIn("state.lastArcWall = now", fb)
        # Model: arc at t=0, server hit one frame later t=0.033: hit look plays once, fallback slash skipped.
        arcWall = 0.0; now = 0.033; done = False
        fallback = (not done) and not (isinstance(arcWall, float) and (now - arcWall) <= 0.45)
        self.assertFalse(fallback)
        parity(self)
if __name__ == "__main__":
    unittest.main()
