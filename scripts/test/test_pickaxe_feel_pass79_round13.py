"""Pickaxe feel pass 79 round 13: look reset cancels the hit frame tween before the bar tween (TEST ONLY)."""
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
class PickaxeFeelPass79Round13Test(unittest.TestCase):
    def test_round_13_clear_frame_tween(self):
        look = fn(code(CLIENT), "local function clearLook()", "local function pickNow()")
        self.assertIn("if state.frameTween then", look)
        self.assertIn("state.frameTween:Cancel()", look)
        self.assertIn("state.frameTween = nil", look)
        self.assertLess(look.index("if state.frameTween then"), look.index("if state.barTween then"))
        self.assertLess(look.index("state.frameTween = nil"), look.index("state.barTween:Cancel()"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
