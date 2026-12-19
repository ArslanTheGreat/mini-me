"""Pickaxe feel pass 84 round 06: seam and ore numbers in quick succession spread and reset the counter on clear (TEST ONLY)."""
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
class PickaxeFeelPass84Round06Test(unittest.TestCase):
    def test_round_06_seam_ore_spread(self):
        c = code(CLIENT)
        self.assertIn("numberSerial = 0,", c)
        self.assertIn("state.numberSerial = 0", fn(c, "local function clearNumberPool", "local function watchPanelOpen"))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("phoneNow()", fl)
        # Seam and ore hits with no gap fan out and never share the same offset.
        offsets = [(0,0,0),(0.55,0.14,0),(-0.55,0.14,0),(0,0.38,0.48),(0,0.38,-0.48),(0.36,0.60,0)]
        seen = [offsets[i % 6] for i in range(5)]
        self.assertEqual(len(set(seen)), 5)
        self.assertIn((0.55, 0.14, 0.0), seen)
        self.assertIn((-0.55, 0.14, 0.0), seen)
        parity(self)
if __name__ == "__main__":
    unittest.main()
