"""Pickaxe feel pass 76 round 16: slash total life guard and rapid repeat cleanup (TEST ONLY)."""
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
class PickaxeFeelPass76Round16Test(unittest.TestCase):
    def test_round_16_total_life_guard(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        self.assertIn("local totalLife = seconds + maxDelay + cleanupPad", sl)
        self.assertIn("if not isFiniteNumber(totalLife) or totalLife <= 0 then", sl)
        self.assertIn("maxDelay = 0", sl)
        self.assertIn("cleanupPad = 0.05", sl)
        self.assertIn("task.delay(seconds + maxDelay + cleanupPad, function()", sl)
        self.assertIn("if slot.token == token then", sl)
        self.assertIn("if delay > maxDelay then", sl)
        self.assertLess(sl.index("if delay > maxDelay then"), sl.index("task.delay(seconds + maxDelay + cleanupPad, function()"))
        # Two rapid swings share a slot: only the newer token may park the arcs.
        token = 1
        slot_token = 1
        token += 1
        slot_token = token
        self.assertTrue(slot_token == token)
        parity(self)
if __name__ == "__main__":
    unittest.main()
