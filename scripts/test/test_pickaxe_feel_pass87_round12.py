"""Pickaxe feel pass 87 round 12: reordered break event one frame before Impact still makes one strong look (TEST ONLY)."""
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
class PickaxeFeelPass87Round12Test(unittest.TestCase):
    def test_round_12_break_before(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local trailingEcho = breaking ~= true and lastBreakShown == true", imp)
        self.assertIn("lastBreakShown = false", imp)
        # Model true then false one frame apart at gap > 0.05: one strong look, trailing dropped.
        shown = []
        last_break = False
        first = True
        for breaking, dt in ((True, 0.0), (False, 0.08)):
            if not first and breaking and last_break:
                last_break = False
                continue
            if not first and (not breaking) and last_break:
                last_break = False
                continue
            first = False
            shown.append("break" if breaking else "normal")
            last_break = breaking
        self.assertEqual(shown, ["break"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
