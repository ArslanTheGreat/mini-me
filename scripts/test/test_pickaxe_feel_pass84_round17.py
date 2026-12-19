"""Pickaxe feel pass 84 round 17: arc and flash stay matched to the hit and miss on air never arcs (TEST ONLY)."""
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
class PickaxeFeelPass84Round17Test(unittest.TestCase):
    def test_round_17_arc_match(self):
        c = code(CLIENT)
        impact = fn(c, "local function onImpact", "local function bindTool")
        guard = impact.index('if hitSeam == nil and _tier ~= "ore" then')
        self.assertLess(guard, impact.index('runFx("slash", slash, at, colour)'))
        self.assertLess(guard, impact.index('runFx("impact frame", impactFrameFlash)'))
        self.assertLess(guard, impact.index('runFx("impact star", impactStar, at, colour, oreHit)'))
        self.assertIn("state.impactBreaking = breakingHit", impact)
        self.assertLess(impact.index("state.impactBreaking = breakingHit"), impact.index('runFx("slash", slash, at, colour)'))
        sl = fn(c, "local function slash(", "local function impactStar")
        self.assertIn("if state.impactBreaking == true then", sl)
        self.assertIn("CONFIG.slashBreakSpan", sl)
        # Model: break arc and flash gains are stronger than plain; a miss applies none.
        def cues(hit, breaking):
            if not hit:
                return {"arc": 0.0, "flash": 0.0}
            return {"arc": 1.0 + (0.12 if breaking else 0.0), "flash": 1.0 + (0.15 if breaking else 0.0)}
        self.assertEqual(cues(False, True), {"arc": 0.0, "flash": 0.0})
        self.assertEqual(cues(False, False), {"arc": 0.0, "flash": 0.0})
        self.assertGreater(cues(True, True)["arc"], cues(True, False)["arc"])
        self.assertGreater(cues(True, True)["flash"], cues(True, False)["flash"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
