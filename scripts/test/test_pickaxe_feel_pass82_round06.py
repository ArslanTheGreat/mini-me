"""Pickaxe feel pass 82 round 06: carryShoulderC0 scales the shoulder grip closer on phone only (TEST ONLY)."""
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
class PickaxeFeelPass82Round06Test(unittest.TestCase):
    def test_round_06_phone_rest_scale(self):
        c = code(CARRY)
        sh = fn(c, "local function carryShoulderC0(st, feel): CFrame?", "local function resolve")
        self.assertIn("if st.phone == true then", sh)
        self.assertIn("local phoneScale = tonumber(PickaxeCarry.PHONE_REST_SCALE) or 0.86", sh)
        self.assertIn("if not isFiniteNumber(phoneScale) or phoneScale <= 0 or phoneScale > 1 then", sh)
        self.assertIn("gripBase = gripBase * phoneScale", sh)
        self.assertLess(sh.index("local gripBase = if okGrip and rawGrip then rawGrip else Vector3.new(1.42, 0.32, -0.58)"), sh.index("if st.phone == true then"))
        self.assertLess(sh.index("gripBase = gripBase * phoneScale"), sh.index("local side = if feel and isFiniteNumber(feel.side)"))
        def grip(phone, scale=0.86):
            g = (1.42, 0.32, -0.58)
            if phone:
                if not isinstance(scale, (int, float)) or scale != scale or scale <= 0 or scale > 1:
                    scale = 0.86
                g = tuple(x * scale for x in g)
            return g
        self.assertEqual(grip(False), (1.42, 0.32, -0.58))
        for got, want in zip(grip(True), (1.42 * 0.86, 0.32 * 0.86, -0.58 * 0.86)):
            self.assertAlmostEqual(got, want, places=6)
        self.assertEqual(grip(True, 0), tuple(x * 0.86 for x in (1.42, 0.32, -0.58)))
        self.assertEqual(grip(True, 2), tuple(x * 0.86 for x in (1.42, 0.32, -0.58)))
        parity(self)
if __name__ == "__main__":
    unittest.main()
