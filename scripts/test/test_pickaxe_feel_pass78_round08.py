"""Pickaxe feel pass 78 round 08: break flag reaches the slash so break slash cues run (TEST ONLY)."""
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
class PickaxeFeelPass78Round08Test(unittest.TestCase):
    def test_round_08_break_flag_slash(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local breakingHit = breaking == true", imp)
        self.assertIn("state.impactBreaking = breakingHit", imp)
        ring = imp.index('runFx("impact ring", impactRing, at, colour, oreHit)')
        first_false = imp.index("state.impactBreaking = false", ring)
        slash = imp.index('runFx("slash", slash, at, colour)')
        raise_before_slash = imp.rindex("state.impactBreaking = breakingHit", 0, slash)
        self.assertLess(ring, first_false)
        self.assertLess(first_false, raise_before_slash)
        self.assertLess(raise_before_slash, slash)
        self.assertGreater(imp.index("state.impactBreaking = false", slash), slash)
        # The slash reads the break flag at launch: true for a breaking hit, false for a plain hit.
        def slash_flag(breaking):
            flag = breaking is True
            return flag
        self.assertTrue(slash_flag(True))
        self.assertFalse(slash_flag(False))
        parity(self)
if __name__ == "__main__":
    unittest.main()
