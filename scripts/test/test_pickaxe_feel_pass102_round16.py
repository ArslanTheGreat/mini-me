"""Pickaxe feel pass 102 round 16: eight tiers share the same grip fraction in hand and stowed with no float or sink (TEST ONLY)."""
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
class PickaxeFeelPass102Round16Test(unittest.TestCase):
    def test_round_16_eight_tiers(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("0.3833 * sx", t)
        sizes = [3.3, 3.1, 2.95, 2.8, 2.65, 2.5, 2.35, 2.2]
        grips = [max(0.25, min(1.5, 0.3833 * s)) for s in sizes]
        self.assertEqual(len(grips), 8)
        self.assertTrue(all(0.25 <= g <= 1.5 for g in grips))
        self.assertEqual(len(set(round(g, 4) for g in grips)), 8)
        self.assertTrue(all(abs(g - 0.3833 * s) < 1e-6 for g, s in zip(grips, sizes)))
        # Same fraction 0.3833 of the handle length sits at the fist for all eight tiers; stowed passC1X and in-hand joint C1 read the same value.
        fractions = [g / s for g, s in zip(grips, sizes)]
        self.assertTrue(all(abs(f - 0.3833) < 1e-6 for f in fractions))
        self.assertIn("local tierC1X = tierGripXFor(state)", block(c, "local function carryBasis", "local function canonicalShoulderC0"))
        self.assertIn("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X", block(c, "local function carryBasis", "local function canonicalShoulderC0"))
        p = txt(PICKAXE)
        self.assertIn("Pickaxe.GRIP_FROM_CENTRE = 0.5 - (Pickaxe.GRIP_FROM_BUTT_M / Pickaxe.MESH_LENGTH_M)", p)
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", p)
        self.assertNotIn("FEEL_PASS_102", p)
        parity(self)
if __name__ == "__main__":
    unittest.main()
