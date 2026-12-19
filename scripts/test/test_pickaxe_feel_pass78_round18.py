"""Pickaxe feel pass 78 round 18: every early step exit restores the carry joint (TEST ONLY)."""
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
class PickaxeFeelPass78Round18Test(unittest.TestCase):
    def test_round_18_step_exits_restore(self):
        s = fn(code(CARRY), "function PickaxeCarry.step(dt)", "local bound = false")
        head = s[:s.index("local step = if type(dt)")]
        self.assertGreaterEqual(head.count("restore(st)"), 4)
        self.assertGreaterEqual(head.count("state = nil"), 3)
        for seg in head.split("if ")[1:]:
            if "state = nil" in seg:
                self.assertIn("restore(st)", seg)
        self.assertIn("if tool.Enabled == false then", head)
        parity(self)
if __name__ == "__main__":
    unittest.main()
