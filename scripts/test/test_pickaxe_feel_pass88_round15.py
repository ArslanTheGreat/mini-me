"""Pickaxe feel pass 88 round 15: breaking hit clears weak spot count so the next segment starts from zero (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass88Round15Test(unittest.TestCase):
    def test_round_15_break_reset(self):
        weak = fn(code(CLIENT), "local function weakSpot", "local function breakDust")
        self.assertIn("if breakingHit then\n\t\tseamHits[seam] = nil", weak)
        self.assertIn("part.Transparency = 1", weak[weak.index("if breakingHit then"):weak.index("local count = (seamHits[seam] or 0) + 1")])
        self.assertIn("pickaxe feel pass 88", raw(CLIENT).lower())
        self.assertIn("seamStageNow(seam, breakingHit)", weak)
        # Model break nil count then next hit count 1.
        hits = {"A": 3}
        hits["A"] = None
        hits["A"] = (hits["A"] or 0) + 1
        self.assertEqual(hits["A"], 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
