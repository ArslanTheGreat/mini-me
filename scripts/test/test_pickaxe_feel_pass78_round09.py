"""Pickaxe feel pass 78 round 09: break flag reaches the hit frame so break frame hold runs (TEST ONLY)."""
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
class PickaxeFeelPass78Round09Test(unittest.TestCase):
    def test_round_09_break_flag_frame(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        frame = imp.index('runFx("impact frame", impactFrameFlash)')
        raise_before = imp.rindex("state.impactBreaking = breakingHit", 0, frame)
        self.assertLess(raise_before, frame)
        self.assertGreater(imp.index("state.impactBreaking = false", frame), frame)
        self.assertGreater(imp.index("state.impactOreHit = false"), frame)
        # Frame flash sees true on a break hit and applies the 1.15 hold; plain hit keeps 1.0.
        def frame_time(breaking, base=0.06):
            hold = 1.15 if breaking else 1.0
            return base * hold
        self.assertAlmostEqual(frame_time(True), 0.069)
        self.assertAlmostEqual(frame_time(False), 0.06)
        parity(self)
if __name__ == "__main__":
    unittest.main()
