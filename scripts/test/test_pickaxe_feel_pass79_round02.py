"""Pickaxe feel pass 79 round 02: carry ready print follows pass 78 (TEST ONLY)."""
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
class PickaxeFeelPass79Round02Test(unittest.TestCase):
    def test_round_02_carry_ready(self):
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("[Carry] feel pass 79 ready: tool and tier swaps drop the old stray grip", raw)
        self.assertIn("[Carry] feel pass 78 ready:", raw)
        self.assertLess(raw.index("[Carry] feel pass 78 ready:"), raw.index("[Carry] feel pass 79 ready:"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
