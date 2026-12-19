"""Pickaxe feel pass 81 round 20: scope, parity, ready prints and untouched protected files (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", cj)
        for bad in (".Transform", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame ="):
            self.assertNotIn(bad, cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_80 = 80", cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_81 = 81", cc)
        rj = CLIENT.read_text(encoding="utf-8")
        rc = CARRY.read_text(encoding="utf-8")
        self.assertLess(rj.index("[Juice] feel pass 80 ready:"), rj.index("[Juice] feel pass 81 ready:"))
        self.assertLess(rc.index("[Carry] feel pass 80 ready:"), rc.index("[Carry] feel pass 81 ready:"))
        for word in ("swing frame", "teleport", "spawn"):
            self.assertIn(word, [l for l in rj.splitlines() if "pass 81 ready:" in l][0])
        self.assertIn("timing", [l for l in rc.splitlines() if "pass 81 ready:" in l][0])
if __name__ == "__main__":
    unittest.main()
