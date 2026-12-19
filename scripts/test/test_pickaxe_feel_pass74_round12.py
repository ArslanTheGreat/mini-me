"""Pickaxe feel pass 74 round 12: pass 74 print and head up attributes (TEST ONLY)."""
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
class PickaxeFeelPass74Round12Test(unittest.TestCase):
    def test_round_12_pass74_ready(self):
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("[Carry] feel pass 74 ready:", raw)
        step = code(CARRY)
        step = step[step.index("function PickaxeCarry.step(dt)"):step.index("local bound = false")]
        self.assertIn('character:SetAttribute("HG_PickCarryHeadUp", if idleRest then 1 else 0)', step)
        self.assertIn("PickaxeCarry.REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit", code(CARRY))
        parity(self)
if __name__ == "__main__":
    unittest.main()
