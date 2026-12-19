"""Pickaxe feel pass 82 round 12: phone hit number keeps a readable text size (TEST ONLY)."""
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
class PickaxeFeelPass82Round12Test(unittest.TestCase):
    def test_round_12_phone_number_size(self):
        c = code(CLIENT)
        pool = fn(c, "local function ensurePool", "local state = {")
        self.assertIn("local poolNumberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)", pool)
        self.assertIn("label.TextSize = poolNumberSize", pool)
        self.assertIn("if phoneNow() then", pool)
        self.assertIn("label.TextSize = math.max(poolNumberSize, 32)", pool)
        self.assertLess(pool.index("label.TextSize = poolNumberSize"), pool.index("label.TextSize = math.max(poolNumberSize, 32)"))
        self.assertLess(pool.index("label.TextSize = math.max(poolNumberSize, 32)"), pool.index("label.TextColor3"))
        self.assertEqual(max(26, 32), 32)
        self.assertEqual(max(40, 32), 40)
        parity(self)
if __name__ == "__main__":
    unittest.main()
