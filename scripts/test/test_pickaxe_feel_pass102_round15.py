"""Pickaxe feel pass 102 round 15: stowed carry basis uses live per-tier grip X and matching C1 fallback (TEST ONLY)."""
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
class PickaxeFeelPass102Round15Test(unittest.TestCase):
    def test_round_15_basis_grip(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        old = "local passC1X = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X) > 0.1 then math.clamp(carryC1.Position.X, 0.5, 2.0) else 1.265"
        self.assertIn(old, b)
        self.assertIn("local tierC1X = tierGripXFor(state)", b)
        self.assertIn("if tierC1X ~= 1.265 then", b)
        self.assertIn("passC1X = tierC1X", b)
        self.assertLess(b.index(old), b.index("local tierC1X = tierGripXFor(state)"))
        self.assertLess(b.index("local tierC1X = tierGripXFor(state)"), b.rindex("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X"))
        self.assertIn("local c1 = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X - passC1X) <= 0.001 then carryC1 else CFrame.new(passC1X, 0, 0)", b)
        self.assertLess(b.rindex("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X"), b.index("local c1 = if finiteCFrame(carryC1)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
