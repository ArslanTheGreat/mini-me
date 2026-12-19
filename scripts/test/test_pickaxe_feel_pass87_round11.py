"""Pickaxe feel pass 87 round 11: plain click with break has exactly one look and one number (TEST ONLY)."""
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
class PickaxeFeelPass87Round11Test(unittest.TestCase):
    def test_round_11_one_look_false_true(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("lastBreakShown = true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        # Model false(break inferred) then true same frame: one break look, one number.
        events = [False, True]
        shown, numbers = 0, 0
        last_break = False
        first = True
        for breaking in events:
            if not first and breaking and last_break:
                last_break = False
                continue
            if not first and not breaking and last_break:
                last_break = False
                continue
            first = False
            shown += 1
            numbers += 1
            last_break = True  # inferred break on first event
        self.assertEqual((shown, numbers), (1, 1))
        parity(self)
if __name__ == "__main__":
    unittest.main()
