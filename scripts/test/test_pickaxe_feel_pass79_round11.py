"""Pickaxe feel pass 79 round 11: bind clears break flags on each pickaxe bind (TEST ONLY)."""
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
class PickaxeFeelPass79Round11Test(unittest.TestCase):
    def test_round_11_bind_break_flags(self):
        bind = fn(code(CLIENT), "local function bindTool(tool)", "local function releaseTool()")
        self.assertIn("state.impactBreaking = false", bind)
        self.assertIn("state.impactBreakHit = false", bind)
        self.assertLess(bind.index("state.impactOreHit = false"), bind.index("state.impactBreaking = false"))
        self.assertLess(bind.index("state.impactBreaking = false"), bind.index("state.impactBreakHit = false"))
        self.assertLess(bind.index("state.impactBreakHit = false"), bind.index('if typeof(tool) ~= "Instance" then'))
        parity(self)
if __name__ == "__main__":
    unittest.main()
