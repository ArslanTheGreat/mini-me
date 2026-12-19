"""Pickaxe feel pass 77 round 11: mismatched swing and arc keys cannot swap arcs (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass77Round11Test(unittest.TestCase):
    def test_round_11_key_guard(self):
        sl = fn(code(CLIENT), "local function slash", "local function sparks")
        self.assertIn('local swingKey = if type(swing) == "table" then swing.key else nil', sl)
        self.assertIn('local arcKey = if type(arc) == "table" then arc.key else nil', sl)
        self.assertIn('if type(swingKey) == "string" and type(arcKey) == "string" and swingKey ~= arcKey then', sl)
        self.assertIn("arc = nil", sl)
        self.assertLess(sl.index("arc = nil"), sl.index("local arcSide = finiteNumber(arc and arc.side, 0)"))
        self.assertLess(sl.index("local center = at - look * 0.45"), sl.index("local swingKey"))
        j = JUICE.read_text(encoding="utf-8")
        swings = re.findall(r'key = "(\w+)", sweep = (-?\d+)', j)
        self.assertEqual(swings[:3], [("down", "0"), ("left", "-1"), ("right", "1")])
        arcs = re.findall(r'\{ key = "(\w+)", tilt = (-?\d+), side = (-?[\d.]+)', j)
        self.assertEqual([a[0] for a in arcs[:3]], ["down", "left", "right"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
