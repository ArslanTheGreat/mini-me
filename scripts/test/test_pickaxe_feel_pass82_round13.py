"""Pickaxe feel pass 82 round 13: phone slash arc keeps a radius and thickness floor (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass82Round13Test(unittest.TestCase):
    def test_round_13_phone_slash_floor(self):
        c = code(CLIENT)
        sl = fn(c, "local function slash", "local function sparks")
        self.assertIn("if phoneNow() then", sl)
        self.assertIn("slashRadius = math.max(slashRadius, PHONE_LAYOUT.arcRadiusMin)", sl)
        self.assertIn("slashThickness = math.max(slashThickness, PHONE_LAYOUT.arcThicknessMin)", sl)
        self.assertLess(sl.index("local slashThickness = math.max(0.01, cfgNum(CONFIG.slashThickness, 0.16))"), sl.index("slashRadius = math.max(slashRadius, PHONE_LAYOUT.arcRadiusMin)"))
        self.assertLess(sl.index("slashThickness = math.max(slashThickness, PHONE_LAYOUT.arcThicknessMin)"), sl.index("local span = math.rad(slashSpanDeg)"))
        self.assertLess(sl.index("local span = math.rad(slashSpanDeg)"), sl.index("local radius = slashRadius * feel.radiusScale"))
        def shape(phone, radius=2.0, thickness=0.16):
            if phone:
                radius = max(radius, 1.8)
                thickness = max(thickness, 0.20)
            return radius, thickness
        self.assertEqual(shape(False), (2.0, 0.16))
        self.assertEqual(shape(True, 1.2, 0.12), (1.8, 0.20))
        self.assertEqual(shape(True, 2.4, 0.24), (2.4, 0.24))
        parity(self)
if __name__ == "__main__":
    unittest.main()
