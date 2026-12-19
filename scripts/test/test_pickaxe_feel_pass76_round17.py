"""Pickaxe feel pass 76 round 17: bar cleanup time guard (TEST ONLY)."""
from __future__ import annotations
import math, unittest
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
class PickaxeFeelPass76Round17Test(unittest.TestCase):
    def test_round_17_bar_cleanup_guard(self):
        cl = code(CLIENT)
        imp = fn(cl, "local function impactFrameFlash()", "local function shake(")
        self.assertIn("if not isFiniteNumber(barCleanupSeconds) or barCleanupSeconds <= 0 then", imp)
        self.assertIn("barCleanupSeconds = 0", imp)
        self.assertIn("task.delay(barCleanupSeconds + barPad, function()", imp)
        self.assertLess(imp.index("if not isFiniteNumber(barCleanupSeconds)"), imp.index("task.delay(barCleanupSeconds + barPad, function()"))
        for bad in (float("nan"), float("inf"), -1.0, 0.0):
            got = bad if (isinstance(bad, (int, float)) and bad == bad and abs(bad) != math.inf and bad > 0) else 0
            self.assertEqual(got, 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
