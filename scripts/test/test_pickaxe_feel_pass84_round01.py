"""Pickaxe feel pass 84 round 01: pass 84 constants and ready print follow pass 83 (TEST ONLY)."""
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
class PickaxeFeelPass84Round01Test(unittest.TestCase):
    def test_round_01_constant(self):
        c = code(CLIENT)
        self.assertIn("local FEEL_PASS_84 = 84", c)
        self.assertIn("local NUMBER_SCREEN_MARGIN = 24", c)
        self.assertIn("local BREAK_BAR_WIDTH_GAIN = 1.12", c)
        self.assertIn("local ORE_BAR_WIDTH_GAIN = 1.06", c)
        self.assertIn("local BREAK_FLASH_ALPHA_GAIN = 0.06", c)
        raw = CLIENT.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Juice] feel pass 84 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Juice] feel pass 83 ready:"), raw.index("[Juice] feel pass 84 ready:"))
        for word in ("stat hit", "spread", "320", "panel opens"):
            self.assertIn(word, lines[0])
        parity(self)
if __name__ == "__main__":
    unittest.main()
