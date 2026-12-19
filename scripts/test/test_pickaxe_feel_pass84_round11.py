"""Pickaxe feel pass 84 round 11: a plain miss on air gives no hit bar, no flash and no number (TEST ONLY)."""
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
class PickaxeFeelPass84Round11Test(unittest.TestCase):
    def test_round_11_air_miss(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        guard = 'if hitSeam == nil and _tier ~= "ore" then'
        self.assertIn("local hitSeam = seamNear(at)", impact)
        self.assertIn(guard, impact)
        self.assertIn("return", impact[impact.index(guard):impact.index(guard) + 80])
        self.assertLess(impact.index(guard), impact.index("state.impactOreHit = oreHit"))
        self.assertLess(impact.index(guard), impact.index("flash(at, colour)"))
        self.assertLess(impact.index(guard), impact.index("floatNumber(at, points, points >= 2)"))
        # Model: no seam and not ore -> no flash, no bar, no number.
        def resolve(seam, tier):
            ore = tier == "ore"
            if seam is None and not ore:
                return None
            return {"flash": True, "bar": True, "number": 1 if seam is None else server_points(2, 0)}
        self.assertIsNone(resolve(None, "seam"))
        self.assertIsNone(resolve(None, "wood"))
        self.assertIsNotNone(resolve(None, "ore"))
        self.assertIsNotNone(resolve("seam", "wood"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
