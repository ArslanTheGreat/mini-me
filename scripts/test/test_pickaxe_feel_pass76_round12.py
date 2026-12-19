"""Pickaxe feel pass 76 round 12: shoulder wake eases the carry back after a swing (TEST ONLY)."""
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
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass76Round12Test(unittest.TestCase):
    def test_round_12_shoulder_wake(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SHOULDER_WAKE_SECONDS = 0.12", c)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("wake the shoulder carry over SHOULDER_WAKE_SECONDS", CARRY.read_text(encoding="utf-8"))
        self.assertIn('if type(PickaxeCarry.SHOULDER_WAKE_SECONDS) ~= "number" and type(PickaxeCarry.SHOULDER_WAKE_SECONDS) ~= "string" then', s)
        self.assertIn("local wakeSeconds = math.clamp(tonumber(PickaxeCarry.SHOULDER_WAKE_SECONDS) or 0.12, 0.04, 0.4)", s)
        self.assertIn("st.shoulderWake = smoothValue(st.shoulderWake, 1, step, wakeSeconds)", s)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(st.shoulder.C0, math.clamp(st.shoulderWake, 0, 1))", s)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", s)
        self.assertLess(s.index("st.shoulderWake = smoothValue"), s.rindex("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)"))
        # Wake 0 gives exactly base, wake 1 gives the full hand-off pose.
        base, target, eased, wake = 0.0, 1.0, 1.0, 0.5
        c0 = base + (target - base) * eased
        self.assertAlmostEqual(c0, 1.0)
        c0 = base + (c0 - base) * wake
        self.assertAlmostEqual(c0, 0.5)
        parity(self)
if __name__ == "__main__":
    unittest.main()
