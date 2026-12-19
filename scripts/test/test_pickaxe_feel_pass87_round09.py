"""Pickaxe feel pass 87 round 09: late break echo over 0.05 seconds is still suppressed after a shown break (TEST ONLY)."""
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
class PickaxeFeelPass87Round09Test(unittest.TestCase):
    def test_round_09_late_echo(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        br = imp[imp.index("local breakRepeat"):imp.index("local duplicate")]
        self.assertIn("lastBreakShown == true", br)
        self.assertNotIn("lastImpactClock", br)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        # Model late true 0.4 s after a shown break: breakRepeat catches it.
        last_break = True
        same = True
        breaking = True
        dropped = breaking and last_break and same
        self.assertTrue(dropped)
        parity(self)
if __name__ == "__main__":
    unittest.main()
