"""Pickaxe feel pass 78 round 17: break slash cues are live code in slash (TEST ONLY)."""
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
class PickaxeFeelPass78Round17Test(unittest.TestCase):
    def test_round_17_break_slash_live(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        for s in ("breakSpan", "breakThick", "breakCrest", "breakLeadFlare", "breakRim", "breakStagger"):
            self.assertIn(s, sl)
        self.assertGreaterEqual(sl.count("if state.impactBreaking == true then"), 12)
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        slash_i = imp.index('runFx("slash", slash, at, colour)')
        raise_i = imp.rindex("state.impactBreaking = breakingHit", 0, slash_i)
        fall_i = imp.index("state.impactBreaking = false", slash_i)
        self.assertLess(raise_i, slash_i)
        self.assertLess(slash_i, fall_i)
        parity(self)
if __name__ == "__main__":
    unittest.main()
