"""Pickaxe feel pass 87 round 18: CorePop drop banner never draws an impact look or number (TEST ONLY)."""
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
class PickaxeFeelPass87Round18Test(unittest.TestCase):
    def test_round_18_corepop_separate(self):
        c = code(CLIENT)
        pop = fn(c, "local function onCorePop", "local lastImpactAt, lastImpactTier")
        for bad in ("onImpact(", "floatNumber(", "impactFrameFlash(", "flash(", "slash("):
            self.assertNotIn(bad, pop)
        self.assertIn('keepRemote(pop.OnClientEvent:Connect(onCorePop))', c)
        self.assertIn('keepRemote(impact.OnClientEvent:Connect(onImpact))', c)
        self.assertIn("lastBreakShown = true", fn(c, "local function onImpact", "local function bindTool"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
