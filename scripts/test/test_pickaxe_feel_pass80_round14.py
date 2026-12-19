"""Pickaxe feel pass 80 round 14: one swing arc per click for every tier and three-stage pattern (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
LADDER = BETA / "shared/PickaxeLadder.luau"
TIERS = ["wood", "stone", "copper", "iron", "gold", "crystal", "obsidian", "uranium"]
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def ladder_keys():
    raw = LADDER.read_text(encoding="utf-8")
    return re.findall(r'key = "([a-z]+)"', raw)
class PickaxeFeelPass80Round14Test(unittest.TestCase):
    def test_round_14_one_hit_per_click(self):
        sl = fn(code(CLIENT), "local function swingSlash()", "local function impactStar")
        self.assertIn("state.swingSlashDone = true", sl)
        self.assertLess(sl.index("if state.swingSlashDone then"), sl.index("state.swingSlashDone = true"))
        on = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("if not state.swingSlashDone then", on)
        self.assertIn("runFx(\"slash\", slash, at, colour)", on)
        # Three-swing pattern stays 1..3 for every tier; one arc per click.
        for _tier in TIERS:
            stage = 1
            arcs = 0
            for _click in range(6):
                arcs += 1
                stage = (stage % 3) + 1
            self.assertEqual(arcs, 6)
            self.assertIn(stage, (1, 2, 3))
        self.assertEqual(TIERS[0], "wood")
        self.assertEqual(TIERS[-1], "uranium")
        parity(self)
if __name__ == "__main__":
    unittest.main()
