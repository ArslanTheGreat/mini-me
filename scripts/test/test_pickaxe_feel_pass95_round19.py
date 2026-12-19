"""Pickaxe feel pass 95 round 19: forge pattern guards (TEST ONLY)."""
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
class PickaxeFeelPass95Round19Test(unittest.TestCase):
    def test_round_19_forge_guards(self):
        j = code(CLIENT)
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_95 = 95", c)
        self.assertIn("local FEEL_PASS_95 = 95", j)
        slash = fn(j, "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", slash)
        self.assertIn("local at = pickaxeHeadPoint()", slash)
        self.assertIn("runFx(\"slash\", slash, at, profileNow().glow)", slash)
        imp = fn(j, "local function onImpact", "local function bindTool")
        self.assertIn("local duplicate = lastImpactAt == at and lastImpactTier == _tier and lastImpactColour == hitColour", imp)
        self.assertIn("local points = Juice.hitPoints(pickNow(), hits)", imp)
        self.assertIn("LastHitPoints", imp)
        self.assertIn("oreHit", imp)
        # Protected Pickaxe, PickaxeJuice and Tools stay without pass 95 marker; pick head stays visual only (no part C0 writes in juice).
        for path in (PICK, JUICE):
            self.assertNotIn("FEEL_PASS_95", raw(path), path.name)
        self.assertEqual(j.count("SetAttribute"), 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
