"""Pickaxe feel pass 84 round 18: hit number sizing keeps phone floor and desktop values (TEST ONLY)."""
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
def server_points(pick, hits_before):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    return points
class PickaxeFeelPass84Round18Test(unittest.TestCase):
    def test_round_18_number_size(self):
        c = code(CLIENT)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("label.TextSize = if critical then criticalSize else numberSize", fl)
        self.assertIn("if phoneNow() then", fl)
        self.assertIn("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)", fl)
        self.assertLess(fl.index("label.TextSize = if critical then criticalSize else numberSize"), fl.index("label.TextSize = math.max(label.TextSize, PHONE_LAYOUT.numberMin)"))
        self.assertIn("numberMin = 32,", c)
        self.assertIn("local numberAt = numberOrigin(at, state.numberSerial, phoneNow())", fl)
        self.assertIn("local FEEL_PASS_84 = 84", c)
        def size(phone, critical, phone_layout=True):
            number, crit = 26, 34
            s = crit if critical else number
            if phone and phone_layout:
                s = max(s, 32)
            return s
        self.assertEqual(size(False, False), 26)
        self.assertEqual(size(False, True), 34)
        self.assertEqual(size(True, False), 32)
        self.assertEqual(size(True, True), 34)
        # Pool creation phone guard stays too.
        self.assertIn("label.TextSize = math.max(poolNumberSize, 32)", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
