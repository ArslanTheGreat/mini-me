"""Pickaxe feel pass 102 round 19: old carry geometry pins stay intact so earlier feel tests keep passing (TEST ONLY)."""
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
class PickaxeFeelPass102Round19Test(unittest.TestCase):
    def test_round_19_old_pins(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        self.assertIn("handleCF = CFrame.fromMatrix(grip + shaft * 1.265, buttAxis, acrossAxis, tipsAxis) * CFrame.Angles(math.rad(math.clamp(restTiltDeg, -15, 15)), math.rad(math.clamp(restYawDeg, -15, 15)), math.rad(math.clamp(restRollDeg, -15, 15)))", c)
        self.assertIn("handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))", c)
        self.assertIn("local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)", c)
        self.assertIn("local passC1X = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X) > 0.1 then math.clamp(carryC1.Position.X, 0.5, 2.0) else 1.265", c)
        b = block(c, "local function carryBasis", "local function canonicalShoulderC0")
        self.assertLess(b.index("handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))"), b.index("local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"))
        self.assertLess(b.index("local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"), b.index("local tierC1X = tierGripXFor(state)"))
        self.assertLess(b.index("local tierC1X = tierGripXFor(state)"), b.index("local c1 = if finiteCFrame(carryC1)"))
        self.assertEqual(c.count("PickaxeCarry.CARRY_C1_X = 1.265"), 1)
        self.assertIn('PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"', c)
        self.assertIn('PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"', c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
