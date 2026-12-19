"""Pickaxe feel pass 78 round 16: break values stay single-use across passes (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass78Round16Test(unittest.TestCase):
    def test_round_16_single_use(self):
        cl = code(CLIENT)
        self.assertEqual(cl.count("local breakFrameHold = math.clamp(finiteNumber(CONFIG.breakImpactFrameHold, 1.15), 1, 1.4)"), 1)
        self.assertEqual(cl.count("local oreBarHold = math.clamp(finiteNumber(CONFIG.oreImpactBarHold, 1.12), 1, 1.4)"), 1)
        self.assertEqual(cl.count("seconds = seconds * breakFrameHold"), 1)
        self.assertEqual(cl.count("barSeconds = barSeconds * oreBarHold"), 1)
        imp = fn(cl, "local function impactFrameFlash()", "local function shake(")
        self.assertLess(imp.index("seconds = seconds * breakFrameHold"), imp.index("local hot = Juice.hitHot(stage)"))
        self.assertLess(imp.index("barSeconds = barSeconds * oreBarHold"), imp.index("barCleanupSeconds = barSeconds"))
        self.assertEqual(imp.count("barCleanupSeconds = barSeconds"), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
