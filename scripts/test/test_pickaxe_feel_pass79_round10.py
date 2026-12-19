"""Pickaxe feel pass 79 round 10: a tool removed or destroyed while carried drops the grip (TEST ONLY)."""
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
class PickaxeFeelPass79Round10Test(unittest.TestCase):
    def test_round_10_step_parent_grip(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        blk = s[s.index("if not character.Parent or tool.Parent ~= character then"):s.index("if tool.Enabled == false then")]
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", blk)
        self.assertLess(blk.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), blk.index("restore(st)"))
        self.assertLess(blk.index("restore(st)"), blk.index("state = nil"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
