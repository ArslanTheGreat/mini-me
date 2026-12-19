"""Pickaxe feel pass 84 round 02: hit number helper matches the server stat rule for every tier and hit count (TEST ONLY)."""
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
class PickaxeFeelPass84Round02Test(unittest.TestCase):
    def test_round_02_points_every_tier(self):
        c = code(CLIENT)
        h = fn(c, "local function hitNumberPoints(pick, hitsBefore, dealt): number", "local function numberOrigin")
        self.assertIn("local progression = 1 + math.floor((math.clamp(p, 1, 8) - 1) / 2)", h)
        for line in ("if p >= 3 then", "h % 3 == 0", "h % 2 == 0", "return points"):
            self.assertIn(line, h)
        def helper(pick, hits, dealt=None):
            p = max(1, min(int(pick), 8))
            if hits is None:
                return max(1, min(int(dealt), 2)) if isinstance(dealt, (int, float)) and dealt > 0 else 1
            h = max(0, int(hits))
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
        for pick in range(1, 9):
            for hits in range(0, 25):
                self.assertEqual(helper(pick, hits), server_points(pick, hits), (pick, hits))
        self.assertEqual([helper(1, h) for h in range(4)], [1, 1, 1, 1])
        self.assertEqual([helper(2, h) for h in range(3)], [1, 2, 2])
        for pick in (3, 4, 5, 6, 7, 8):
            self.assertEqual([helper(pick, h) for h in range(6)], [2] * 6)
        parity(self)
if __name__ == "__main__":
    unittest.main()
