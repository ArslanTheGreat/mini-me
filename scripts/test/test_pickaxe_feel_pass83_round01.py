"""Pickaxe feel pass 83 round 01: pass 83 carry constant and ready print follow pass 82 (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class PickaxeFeelPass83Round01Test(unittest.TestCase):
    def test_round_01_carry_constant(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.FEEL_PASS_83 = 83", c)
        self.assertLess(c.index("PickaxeCarry.FEEL_PASS_82 = 82"), c.index("PickaxeCarry.FEEL_PASS_83 = 83"))
        raw = CARRY.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Carry] feel pass 83 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Carry] feel pass 82 ready:"), raw.index("[Carry] feel pass 83 ready:"))
        for word in ("touch", "latches", "recomputes"):
            self.assertIn(word, lines[0])
        parity(self)
if __name__ == "__main__":
    unittest.main()
