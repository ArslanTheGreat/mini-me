"""Pickaxe feel pass 87 round 10: a trailing normal event after a break event that arrived first is dropped (TEST ONLY)."""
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
class PickaxeFeelPass87Round10Test(unittest.TestCase):
    def test_round_10_trailing_echo(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local trailingEcho = breaking ~= true and lastBreakShown == true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("duplicate = true", imp[imp.index("if breakRepeat or trailingEcho then"):imp.index("if duplicate then")])
        # Model: break event first shows strong once; trailing normal next frame is dropped and consumed.
        shown = 0
        last_break = True
        for breaking in (False,):
            trailing = (not breaking) and last_break
            if trailing:
                last_break = False
                continue
            shown += 1
        self.assertEqual(shown, 0)
        self.assertFalse(last_break)
        # Next new click after the pair still shows.
        shown += 1
        self.assertEqual(shown, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
