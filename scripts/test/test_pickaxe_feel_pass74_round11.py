"""Pickaxe feel pass 74 round 11: map copies and protected Pickaxe unchanged (TEST ONLY)."""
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
class PickaxeFeelPass74Round11Test(unittest.TestCase):
    def test_round_11_copy_parity_and_protected(self):
        import hashlib
        self.assertIn("PickaxeCarry.FEEL_PASS_74 = 74", code(MAP/"Client/PickaxeCarry.luau"))
        self.assertEqual(hashlib.sha256((BETA/"shared/Pickaxe.luau").read_bytes()).hexdigest(),
                         "153f021c0278137f5499ebb58839867f75ea01c7d9daf3606bb0de189edcfd92")
        parity(self)
if __name__ == "__main__":
    unittest.main()
