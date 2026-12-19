"""Pickaxe feel pass 79 round 12: bind a different pickaxe clears the old swing look first (TEST ONLY)."""
from __future__ import annotations
import unittest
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
class PickaxeFeelPass79Round12Test(unittest.TestCase):
    def test_round_12_bind_clears_look(self):
        bind = fn(code(CLIENT), "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("if state.tool ~= nil and state.tool ~= tool then", bind)
        self.assertIn("clearLook()", bind)
        self.assertLess(bind.index("if state.tool ~= nil and state.tool ~= tool then"), bind.index("clearLook()"))
        self.assertLess(bind.index("clearLook()"), bind.index("state.tool = tool"))
        self.assertLess(bind.index("state.tool = tool"), bind.index('print(string.format("[Juice] %s in hand'))
        parity(self)
if __name__ == "__main__":
    unittest.main()
