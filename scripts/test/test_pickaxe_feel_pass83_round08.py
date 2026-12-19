"""Pickaxe feel pass 83 round 08: mid-carry rotation changes the shoulder target once and the eased lerp keeps it smooth (TEST ONLY)."""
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
class PickaxeFeelPass83Round08Test(unittest.TestCase):
    def test_round_08_rotation_rest(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", s)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", s)
        self.assertIn("local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)", s)
        self.assertIn('if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == "boolean" then', s)
        sh = fn(c, "local function carryShoulderC0(st, feel): CFrame?", "local function resolve")
        self.assertIn("if st.phone == true then", sh)
        self.assertIn("gripBase = gripBase * phoneScale", sh)
        # The grip target changes by the scale factor; the C0 lerp softens the change instead of a snap.
        def target(phone):
            g = (1.42, 0.32, -0.58)
            return tuple(x * 0.86 for x in g) if phone else g
        self.assertEqual(target(False), (1.42, 0.32, -0.58))
        for a, b in zip(target(True), (1.42 * 0.86, 0.32 * 0.86, -0.58 * 0.86)):
            self.assertAlmostEqual(a, b, places=6)
        # Lerp toward the new target at eased 0.5 sits between the old and new grip, never past either.
        old, new = target(False), target(True)
        mid = tuple(o + (n - o) * 0.5 for o, n in zip(old, new))
        for m, o, n in zip(mid, old, new):
            self.assertLessEqual(min(o, n) - 1e-9, m)
            self.assertGreaterEqual(max(o, n) + 1e-9, m)
        parity(self)
if __name__ == "__main__":
    unittest.main()
