"""Pickaxe feel pass 82 round 20: pass 82 scope, parity, protected juice and no double input path (TEST ONLY)."""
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
class PickaxeFeelPass82Round20Test(unittest.TestCase):
    def test_round_20_scope(self):
        parity(self)
        cj = code(CLIENT)
        cc = code(CARRY)
        self.assertNotIn("SetAttribute", cj)
        for bad in (".Transform", "R15", "Handle.CFrame =", "arm.CFrame =", "torso.CFrame ="):
            self.assertNotIn(bad, cc)
        for bad in ("ContextActionService", "BindAction", "InputBegan", "InputChanged", "Tool.Activated"):
            self.assertNotIn(bad, cj)
        self.assertIn("PickaxeCarry.FEEL_PASS_81 = 81", cc)
        self.assertIn("PickaxeCarry.FEEL_PASS_82 = 82", cc)
        rj = CLIENT.read_text(encoding="utf-8")
        rc = CARRY.read_text(encoding="utf-8")
        self.assertLess(rj.index("[Juice] feel pass 81 ready:"), rj.index("[Juice] feel pass 82 ready:"))
        self.assertLess(rc.index("[Carry] feel pass 81 ready:"), rc.index("[Carry] feel pass 82 ready:"))
        juice_bytes = JUICE.read_bytes()
        self.assertEqual(len(juice_bytes), 39766)
        self.assertEqual(hashlib.sha256(juice_bytes).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertIn("local UserInputService = game:GetService(\"UserInputService\")", cj)
        self.assertIn("local UserInputService = game:GetService(\"UserInputService\")", cc)
if __name__ == "__main__":
    unittest.main()
