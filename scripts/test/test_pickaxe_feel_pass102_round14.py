"""Pickaxe feel pass 102 round 14: per-tier grip X helper reads GripC1, joint C1 or handle size with clamp (TEST ONLY)."""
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
class PickaxeFeelPass102Round14Test(unittest.TestCase):
    def test_round_14_grip_helper(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        h = block(c, "local CARRY_GRIP_X_FALLBACK = 1.265", "local function restore(st)")
        self.assertIn("local function gripXFromCFrame(cf): number?", h)
        self.assertIn("CARRY_GRIP_X_FALLBACK = 1.265", h)
        self.assertIn("cf.Position.X", h)
        self.assertIn("math.abs(x) <= 0.1", h)
        self.assertIn("math.clamp(math.abs(x), 0.25, 1.5)", h)
        t = block(c, "local function tierGripXFor(st): number", "local function restore(st)")
        self.assertIn('tool:GetAttribute("GripC1")', t)
        self.assertIn("gripXFromCFrame(st.joint.C1)", t)
        self.assertIn("0.3833 * sx", t)
        self.assertIn("math.clamp(0.3833 * sx, 0.25, 1.5)", t)
        self.assertIn("gripXFromCFrame(carryC1)", t)
        self.assertIn("return x or CARRY_GRIP_X_FALLBACK", t)
        self.assertLess(c.index("local function tierGripXFor"), c.index("local function carryBasis"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
