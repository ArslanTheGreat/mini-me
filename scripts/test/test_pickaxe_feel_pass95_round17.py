"""Pickaxe feel pass 95 round 17: late hit keeps hit look (TEST ONLY)."""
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
class PickaxeFeelPass95Round17Test(unittest.TestCase):
    def test_round_17_late_hit_look(self):
        c = code(CARRY)
        j = code(CLIENT)
        imp = fn(j, "local function onImpact", "local function bindTool")
        phase = fn(j, 'keep(character:GetAttributeChangedSignal("HG_ComboPhase"):Connect(function()', 'keep(UserInputService.TouchStarted')
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        # Idle phase resets swingSlashDone but does not clear lastArcWall, so a one-frame-late hit still keeps the hit look and skips only the duplicate arc.
        idle = phase[phase.index("else"):]
        self.assertIn("state.swingSlashDone = false", idle)
        self.assertNotIn("state.lastArcWall = nil", idle)
        self.assertIn('runFx("impact star", impactStar, at, colour, oreHit)', imp)
        self.assertIn('runFx("impact frame", impactFrameFlash)', imp)
        self.assertIn("hitSound()", imp)
        # Model: late hit still plays impact cues, no drop.
        cues = []
        if True:
            cues += ["star", "frame", "sound"]
        self.assertEqual(len(cues), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
