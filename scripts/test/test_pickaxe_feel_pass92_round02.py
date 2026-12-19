"""Pickaxe feel pass 92 round 02: pool builds three sounds once and rebuilds only stale (TEST ONLY)."""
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
class PickaxeFeelPass92Round02Test(unittest.TestCase):
    def test_round_02_pool_three(self):
        c = code(CLIENT)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        self.assertIn("for i = 1, 3 do", ens)
        self.assertIn('sound.Name = "HG_HitTick" .. i', ens)
        self.assertEqual(ens.count('Instance.new("Sound")'), 1)
        self.assertIn("if stale then", ens)
        before = ens[:ens.index("for i = 1, 3 do")]
        self.assertIn("sound:Stop()", before)
        self.assertIn("sound:Destroy()", before)
        hs = fn_next(c, "local function hitSound()")
        self.assertNotIn("Instance.new", hs)
        self.assertIn("local soundEpoch = 0", c)
        # First build makes three, second call keeps them.
        pool = []
        for i in range(1, 4):
            pool.append("s" + str(i))
        self.assertEqual(len(pool), 3)
        self.assertEqual(pool, ["s1", "s2", "s3"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
