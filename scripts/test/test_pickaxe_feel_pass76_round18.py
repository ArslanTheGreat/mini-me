"""Pickaxe feel pass 76 round 18: release cancels the hit frame tween (TEST ONLY)."""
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
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass76Round18Test(unittest.TestCase):
    def test_round_18_release_cancels_frame(self):
        cl = code(CLIENT)
        rel = fn(cl, "local function releaseTool()", "local function watchCharacter")
        self.assertIn("if state.barTween then", rel)
        self.assertIn("if state.frameTween then", rel)
        self.assertIn("state.frameTween:Cancel()", rel)
        self.assertIn("state.frameTween = nil", rel)
        self.assertLess(rel.index("state.barTween = nil"), rel.index("if state.frameTween then"))
        self.assertLess(rel.index("state.frameTween = nil"), rel.index("state.nextSlash = 0"))
        self.assertIn("state.impactToken += 1", rel)
        self.assertLess(rel.index("state.impactToken += 1"), rel.index("if state.frameTween then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
