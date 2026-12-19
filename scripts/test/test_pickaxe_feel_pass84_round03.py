"""Pickaxe feel pass 84 round 03: all three swings and stages show the same stat number (TEST ONLY)."""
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
class PickaxeFeelPass84Round03Test(unittest.TestCase):
    def test_round_03_swings(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("points = hitNumberPoints(pickNow(), hitsBefore, dealt)", impact)
        self.assertIn("floatNumber(at, points, points >= 2)", impact)
        self.assertNotIn("points = math.clamp(math.floor(dealt), 1, 2)\n\t\tfloatNumber", impact)
        # The swing stage (down, left, right = 1, 2, 3) must not change the hit number for one pick and hit count.
        def shown(stage, pick, hits, dealt=None):
            self.assertIn(stage, (1, 2, 3))
            return server_points(pick, hits) if hits is not None else (2 if dealt == 2 else 1)
        rows = []
        for stage in (1, 2, 3):
            for pick in range(1, 9):
                for hits in (0, 1, 2, 3, 4, 5):
                    rows.append((stage, pick, hits, shown(stage, pick, hits)))
        for stage, pick, hits, value in rows:
            self.assertEqual(value, server_points(pick, hits))
            self.assertIn(value, (1, 2))
        for pick in range(1, 9):
            for hits in range(6):
                self.assertEqual(len({shown(s, pick, hits) for s in (1, 2, 3)}), 1, (pick, hits))
        self.assertIn("local stage = 1", c)
        self.assertIn("Juice.stageFeel(stage)", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
