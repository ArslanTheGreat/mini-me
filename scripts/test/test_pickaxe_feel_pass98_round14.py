"""Pickaxe feel pass 98 round 14: juice bindTool keeps clearLook and pass97 timing reset while applying new tier (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS98.md"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass98Round14Test(unittest.TestCase):
    def test_round_14_bind_swap(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_98", ct)
        self.assertIn("FEEL_PASS_98", jt)
        bt = nblock(j, "local function bindTool")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bt)
        self.assertIn("clearLook()", bt)
        self.assertIn("local tierNow = tierKeyOf(tool)", bt)
        self.assertIn("applyTierNow(tierNow, toolChanged)", bt)
        self.assertIn("state.tool = tool", bt)
        self.assertIn("state.swingSlashDone = false", bt)
        self.assertIn("state.lastArcWall = nil", bt)
        self.assertIn("state.tierKey = tierKeyOf(tool)", bt)
        self.assertLess(bt.index("applyTierNow(tierNow, toolChanged)"), bt.index("state.tool = tool"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
