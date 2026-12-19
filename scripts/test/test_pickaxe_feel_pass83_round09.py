"""Pickaxe feel pass 83 round 09: phone hit number floor applies on every hit number, not only the pool label (TEST ONLY)."""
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
class PickaxeFeelPass83Round09Test(unittest.TestCase):
    def test_round_09_hit_number_floor(self):
        c = code(CLIENT)
        hit = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("label.TextSize = if critical then criticalSize else numberSize", hit)
        self.assertIn("if phoneNow() then", hit)
        self.assertIn("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)", hit)
        self.assertLess(hit.index("label.TextSize = if critical then criticalSize else numberSize"), hit.index("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)"))
        self.assertLess(hit.index("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)"), hit.index("label.TextColor3 = if critical"))
        def size(phone, critical, number=26, crit=34):
            s = crit if critical else number
            if phone:
                s = max(s, 32)
            return s
        self.assertEqual(size(False, False), 26)
        self.assertEqual(size(False, True), 34)
        self.assertEqual(size(True, False), 32)
        self.assertEqual(size(True, True), 34)
        self.assertEqual(size(True, False, number=40), 40)
        parity(self)
if __name__ == "__main__":
    unittest.main()
