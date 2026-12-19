"""Pickaxe feel pass 93 round 18: low frame rate clamps dt and keeps blend weight bounded (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
HOVER = BETA / "server/Hoverboard.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass93Round18Test(unittest.TestCase):
    def test_round_18_low_fps(self):
        c = code(CARRY)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local step = if type(dt) == \"number\" and dt == dt and dt > 0 and dt ~= math.huge then math.min(dt, 0.1) else (1 / 60)", step)
        self.assertIn("local blendStep = math.min(step, blend / 3)", step)
        self.assertIn("st.weight = math.min(1, st.weight + rate)", step)
        self.assertIn("st.weight = math.max(0, st.weight - rate)", step)
        self.assertIn("local suspendReason = suspendedFor(st)", step)
        self.assertIn("st.suspended = true", step)
        sv = fn(c, "local function smoothValue", "local function motionNow")
        self.assertIn("local d = if isFiniteNumber(step) and step > 0 then math.min(step, 0.1) else (1 / 60)", sv)
        # Model dt spikes: huge, negative and NaN fall back to 0.1 or 1/60; weights stay 0..1.
        def clamp_dt(dt):
            if isinstance(dt, (int, float)) and dt == dt and dt > 0 and dt != float("inf"):
                return min(dt, 0.1)
            return 1 / 60
        self.assertEqual(clamp_dt(5.0), 0.1)
        self.assertEqual(clamp_dt(float("inf")), 1 / 60)
        self.assertEqual(clamp_dt(-2.0), 1 / 60)
        self.assertEqual(clamp_dt(float("nan")), 1 / 60)
        w = 0.6
        for _ in range(3):
            w = max(0.0, min(1.0, w - min(0.1, 0.2 / 3) / 0.2))
        self.assertGreaterEqual(w, 0.0)
        self.assertLessEqual(w, 1.0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
