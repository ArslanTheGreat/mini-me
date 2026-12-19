"""Pickaxe feel pass 78 round 03: disabled tool detaches the carry clean (TEST ONLY)."""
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
class PickaxeFeelPass78Round03Test(unittest.TestCase):
    def test_round_03_disabled_detach(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("if not character.Parent or tool.Parent ~= character then", s)
        a = s.index("if not character.Parent or tool.Parent ~= character then")
        b = s.index("local joint = resolve(st)", a)
        blk = s[a:b]
        self.assertIn("if tool.Enabled == false then", blk)
        self.assertIn("restore(st)", blk)
        self.assertIn("clearAttributes(character, tool)", blk)
        self.assertIn("dropDiedConn(st)", blk)
        self.assertIn("state = nil", blk)
        en = blk.index("if tool.Enabled == false then")
        self.assertLess(en, blk.index("state = nil", en))
        self.assertLess(blk.index("dropStrayRightGrip", en), blk.index("state = nil", en))
        parity(self)
if __name__ == "__main__":
    unittest.main()
