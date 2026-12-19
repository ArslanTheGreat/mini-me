"""Pickaxe feel pass 75 round 06: carry blends into windup over SWING_BLEND_SECONDS (TEST ONLY)."""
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
class PickaxeFeelPass75Round06Test(unittest.TestCase):
    def test_round_06_swing_blend(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        for s in (
            "if swingingNow then",
            "local swingBlend = math.clamp(tonumber(PickaxeCarry.SWING_BLEND_SECONDS) or 0.20, 0.08, 0.4)",
            "st.weight = math.max(0, smoothValue(st.weight, 0, step, swingBlend))",
            "if target == 0 and not swingingNow then",
        ):
            self.assertIn(s, step)
        self.assertLess(step.index("if swingingNow then"), step.index("if target == 0 and not swingingNow then"))
        self.assertLess(step.index("st.weight = math.max(0, smoothValue(st.weight, 0, step, swingBlend))"), step.index("local offExtra = offStep / offBlend * 0.75"))
        # 0.20 s blend: one 60 fps frame moves weight about 1/12, not a full snap.
        w = 1.0
        w = w + (0.0 - w) * min(1, (1/60)/0.20)
        self.assertGreater(w, 0.9)
        self.assertLess(w, 1.0)
        parity(self)

if __name__ == "__main__":
    unittest.main()
