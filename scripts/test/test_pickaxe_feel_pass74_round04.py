"""Pickaxe feel pass 74 round 04: stray RightGrip weld removed in idle (TEST ONLY)."""
from __future__ import annotations
import math, unittest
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
class PickaxeFeelPass74Round04Test(unittest.TestCase):
    def test_round_04_drop_stray_right_grip(self):
        c = code(CARRY)
        self.assertIn("local function dropStrayRightGrip(arm, handle, tool)", c)
        fn = c[c.index("local function dropStrayRightGrip"):c.index("function PickaxeCarry.step(dt)")]
        for s in (
            'if child.Name == "RightGrip" and (child:IsA("Weld") or child:IsA("Motor6D")) then',
            "child:Destroy()",
            "for _, holder in ipairs({ arm, handle, tool }) do",
        ):
            self.assertIn(s, fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("if target == 1 or (not swingingNow) then", step)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", step)
        parity(self)
if __name__ == "__main__":
    unittest.main()
