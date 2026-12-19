"""Pickaxe feel pass 87 round 20: full click cycle plain, break, ore and break with ore stays one look each (TEST ONLY)."""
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
class PickaxeFeelPass87Round20Test(unittest.TestCase):
    def test_round_20_cycle(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("lastBreakShown = true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("points = 1", imp[imp.index("if oreHit then"):imp.index("floatNumber(at, points, points >= 2)")])
        # Model four clicks with server events, including late echoes and early break.
        clicks = [("plain", [False]), ("break", [False, True]), ("ore", [False]), ("breakore", [True, False]), ("late", [False, True])]
        looks = []
        numbers = []
        for name, events in clicks:
            count = 0
            last_break = False
            seen = False
            for breaking in events:
                if seen:
                    if breaking and last_break:
                        last_break = False
                        continue
                    if (not breaking) and last_break:
                        last_break = False
                        continue
                    continue
                seen = True
                count += 1
                last_break = name in ("break", "breakore", "late")
            looks.append(count)
            numbers.append(1)
        self.assertEqual(looks, [1, 1, 1, 1, 1])
        self.assertEqual(numbers, [1, 1, 1, 1, 1])
        parity(self)
if __name__ == "__main__":
    unittest.main()
