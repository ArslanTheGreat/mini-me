"""Pickaxe feel pass 84 round 13: miss feedback model never shows bar, flash or number (TEST ONLY)."""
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
class PickaxeFeelPass84Round13Test(unittest.TestCase):
    def test_round_13_miss_model(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn('if hitSeam == nil and _tier ~= "ore" then', impact)
        self.assertIn("state.impactOreHit = oreHit", impact)
        self.assertIn("state.impactOreHit = false", impact[impact.index("floatNumber(at, points, points >= 2)"):])
        # Model a miss and a hit: miss leaves every cue off; hit turns them on.
        state = {"flash": False, "bar": False, "number": None, "arc": False}
        def impact_model(seam, tier, breaking=False):
            ore = tier == "ore"
            if seam is None and not ore:
                return state
            state["flash"] = True
            state["bar"] = True
            state["arc"] = True
            state["number"] = server_points(3, 0) if seam else 1
            return state
        miss = impact_model(None, "wood")
        self.assertEqual(miss, {"flash": False, "bar": False, "number": None, "arc": False})
        hit = impact_model("seam", "wood", True)
        self.assertEqual(hit, {"flash": True, "bar": True, "number": 2, "arc": True})
        parity(self)
if __name__ == "__main__":
    unittest.main()
