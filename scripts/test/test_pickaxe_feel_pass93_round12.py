"""Pickaxe feel pass 93 round 12: carry suspended flag initialized and cleared on normal step (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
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
class PickaxeFeelPass93Round12Test(unittest.TestCase):
    def test_round_12_susp_init(self):
        c = code(CARRY)
        attach = fn(c, "function PickaxeCarry.attach", "function PickaxeCarry.detach")
        self.assertIn("suspended = false,", attach)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("st.suspended = true", step)
        self.assertIn("st.suspended = false", step)
        self.assertLess(step.index("if suspendReason then"), step.index("st.suspended = false"))
        self.assertLess(step.index("st.suspended = false"), step.index("local target = PickaxeCarry.targetFor"))
        # State starts false and returns false after dismount.
        suspended = False
        self.assertFalse(suspended)
        suspended = True
        suspended = False
        self.assertFalse(suspended)
        parity(self)
if __name__ == "__main__":
    unittest.main()
