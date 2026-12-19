"""Pickaxe feel pass 75 round 08: slash linger is capped and cleanup waits for the slowest segment (TEST ONLY)."""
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
class PickaxeFeelPass75Round08Test(unittest.TestCase):
    def test_round_08_slash_linger_and_cleanup(self):
        j = code(JUICE)
        self.assertIn("slashLingerCap = 1.10,", j)
        self.assertIn("slashCleanupPad = 0.05,", j)
        c = code(CLIENT)
        sl = fn(c, "local function slash", "local function sparks")
        for s in (
            "local slashLingerCap = math.clamp(finiteNumber(CONFIG.slashLingerCap, 1.10), 0.6, 1.5)",
            "seconds = math.clamp(seconds, 0.5, slashLingerCap)",
            "local maxDelay = 0",
            "if delay > maxDelay then",
            "maxDelay = delay",
            "local cleanupPad = math.clamp(finiteNumber(CONFIG.slashCleanupPad, 0.05), 0, 0.12)",
            "task.delay(seconds + maxDelay + cleanupPad, function()",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("seconds = seconds * Juice.hitStreakAfterglow(state.hitHeat)"), sl.index("seconds = math.clamp(seconds, 0.5, slashLingerCap)"))
        self.assertLess(sl.index("maxDelay = delay"), sl.index("task.delay(seconds + maxDelay + cleanupPad, function()"))
        # Two-slot, 7-segment slash: worst tail delay is (segments-1)*stagger + tailHold, and cleanup covers it.
        stagger = 0.016
        tail = 0.02
        max_delay = 6 * stagger + tail
        cleanup = 1.0 + max_delay + 0.05
        self.assertGreater(cleanup, 1.0 + max_delay)
        self.assertLessEqual(cleanup, 1.35)
        parity(self)

if __name__ == "__main__":
    unittest.main()
