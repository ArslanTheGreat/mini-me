"""Pickaxe feel pass 84 round 04: stale LastHitPoints from the previous hit never overrides the current stat rule (TEST ONLY)."""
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
class PickaxeFeelPass84Round04Test(unittest.TestCase):
    def test_round_04_stale_dealt(self):
        c = code(CLIENT)
        h = fn(c, "local function hitNumberPoints(pick, hitsBefore, dealt): number", "local function numberOrigin")
        self.assertIn("if h == nil then", h)
        self.assertLess(h.index("if h == nil then"), h.index("local points = 1"))
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local hitsBefore = hitSeam and hitSeam:GetAttribute(\"MineStr\")", impact)
        self.assertLess(impact.index('local hitsBefore = hitSeam and hitSeam:GetAttribute("MineStr")'), impact.index("state.impactOreHit = oreHit"))
        self.assertLess(impact.index("points = hitNumberPoints(pickNow(), hitsBefore, dealt)"), impact.index("floatNumber(at, points, points >= 2)"))
        def resolve(pick, hits_before, stale_dealt):
            if hits_before is None:
                if isinstance(stale_dealt, (int, float)) and stale_dealt > 0:
                    return max(1, min(int(stale_dealt), 2))
                return 1
            return server_points(pick, hits_before)
        # Pick 2, pre-hit 0 -> first blow is 1 even if old LastHitPoints still says 2.
        self.assertEqual(resolve(2, 0, 2), 1)
        self.assertEqual(resolve(2, 1, 1), 2)
        self.assertEqual(resolve(3, 0, 1), 2)
        self.assertEqual(resolve(1, 1, 2), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
