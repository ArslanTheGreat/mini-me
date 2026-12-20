"""Pickaxe feel pass 102 round 17: in hand carry keeps the protected per-tier joint C1 and rest grip C0 (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass102Round17Test(unittest.TestCase):
    def test_round_17_in_hand(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        res = nblock(c, "local function resolve(st)")
        self.assertIn("st.joint = joint", res)
        self.assertIn('local attr = joint:GetAttribute("GripC0")', res)
        self.assertIn("st.restC0 = attr", res)
        step = nblock(c, "function PickaxeCarry.step(dt)")
        self.assertIn("local joint = resolve(st)", step)
        self.assertIn("carryC1 = joint.C1", step)
        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn("tierC1X = tierGripXFor(state)", b)
        self.assertIn("CFrame.new(passC1X, 0, 0)", b)
        self.assertLess(step.index("local joint = resolve(st)"), step.index("carryC1 = joint.C1"))
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", step)
        self.assertNotIn("CFrame.new(1.265, 0, 0)", b)
        parity(self)
if __name__ == "__main__":
    unittest.main()
