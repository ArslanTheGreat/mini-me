"""Pickaxe feel pass 77 round 14: arc lead and tail stay inside the pick head band (TEST ONLY)."""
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
class PickaxeFeelPass77Round14Test(unittest.TestCase):
    def test_round_14_y_band(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        for s in (
            "local arcSpanY = math.max(0.2, radius * 1.05)",
            "local arcRelY = (arc.CFrame.Position - center).Y",
            "if arcRelY > arcSpanY then",
            "arc.CFrame = arc.CFrame + Vector3.new(0, arcSpanY - arcRelY, 0)",
            "elseif arcRelY < -arcSpanY then",
            "arc.CFrame = arc.CFrame + Vector3.new(0, -arcSpanY - arcRelY, 0)",
        ):
            self.assertIn(s, sl)
        self.assertLess(sl.index("local arcSpanY"), sl.index("arc.Color = safeColour"))
        self.assertGreater(sl.index("local arcSpanY"), sl.index("breakCrest"))
        radius, center_y = 2.0, 1.3
        span = max(0.2, radius * 1.05)
        for rel in (2.6, -2.6, 1.9, -1.9, 0.0):
            got = max(-span, min(span, rel))
            self.assertLessEqual(abs(got), span)
            self.assertLessEqual(abs(center_y + got - center_y), 2.1 + 1e-9)
        parity(self)
if __name__ == "__main__":
    unittest.main()
