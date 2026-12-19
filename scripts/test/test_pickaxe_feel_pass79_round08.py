"""Pickaxe feel pass 79 round 08: detach drops the stray grip before the joint restores (TEST ONLY)."""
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
class PickaxeFeelPass79Round08Test(unittest.TestCase):
    def test_round_08_detach_grip(self):
        de = fn(code(CARRY), "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", de)
        self.assertLess(de.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), de.index("st.wasSwinging = false"))
        self.assertLess(de.index("dropStrayRightGrip(st.arm, st.handle, st.tool)"), de.index("restore(st)"))
        self.assertLess(de.index("restore(st)"), de.index("if st.diedConn then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
