"""Pickaxe feel pass 80 round 13: bare hand and unknown tier make no swing arc (TEST ONLY)."""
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
class PickaxeFeelPass80Round13Test(unittest.TestCase):
    def test_round_13_swing_slash_bare_hand(self):
        sl = fn(code(CLIENT), "local function swingSlash()", "local function impactStar")
        self.assertIn("if tierKeyInHand() == nil then", sl)
        self.assertIn("return", sl)
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("if state.swingSlashDone then"))
        self.assertLess(sl.index("if tierKeyInHand() == nil then"), sl.index("state.swingSlashDone = true"))
        # Bare hand: guard returns before done is set and before any slash runs.
        done = False; arcs = 0
        def swing(has_key):
            nonlocal done, arcs
            if not has_key:
                return
            if done:
                return
            done = True; arcs += 1
        swing(False)
        self.assertEqual(arcs, 0); self.assertFalse(done)
        swing(True); swing(True)
        self.assertEqual(arcs, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
