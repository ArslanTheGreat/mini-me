"""Pickaxe feel pass 88 round 05: dust throws more and larger puffs at later seam stages (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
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
class PickaxeFeelPass88Round05Test(unittest.TestCase):
    def test_round_05_dust_stage(self):
        dust = fn(code(CLIENT), "local function impactDust", "local function impactCrack")
        self.assertIn("local dustStage = math.clamp(finiteNumber(state.impactStage, 0), 0, 3)", dust)
        self.assertIn("count = math.min(#made.dust, count + (if dustStage >= 2 then 1 else 0))", dust)
        self.assertIn("impactDustStageGain", dust)
        self.assertIn("size = size * (1 + dustStageNow * math.clamp(finiteNumber(CONFIG.impactDustStageGain, 0.08), 0, 0.3))", dust)
        self.assertIn("count = math.clamp(math.floor(count), 1, #made.dust)", dust)
        def dust(stage, base=4, cap=12, gain=0.08):
            count = min(cap, base + (1 if stage >= 2 else 0))
            size = 0.22 * (1 + (stage * gain if stage > 0 else 0))
            return count, size
        self.assertEqual(dust(0)[0], 4)
        self.assertEqual(dust(2)[0], 5)
        self.assertGreater(dust(3)[1], dust(1)[1])
        parity(self)
if __name__ == "__main__":
    unittest.main()
