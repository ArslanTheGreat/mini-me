"""Pickaxe feel pass 74 round 08: pass 73 vertical white slash preserved (TEST ONLY)."""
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
class PickaxeFeelPass74Round08Test(unittest.TestCase):
    def test_round_08_slash_preserved(self):
        j = code(JUICE)
        c = code(CLIENT)
        for s in ("slashVerticalRight = 0.10", "slashVerticalLift = 0.06", "slashVerticalEdge = 0.22"):
            self.assertIn(s, j)
        self.assertIn("slashVerticalRight", c)
        self.assertIn("slashVerticalLift", c)
        self.assertIn("slashVerticalEdge", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_74 = 74", code(CARRY))
        parity(self)
if __name__ == "__main__":
    unittest.main()
