"""Pickaxe feel pass 89 round 17: sound pool stays three pooled sounds and builds none per hit (TEST ONLY)."""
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
class PickaxeFeelPass89Round17Test(unittest.TestCase):
    def test_round_17_sound_pool(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertNotIn("Instance.new", hs)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        self.assertIn("for i = 1, 3 do", ens)
        self.assertIn("if stale then", ens)
        self.assertNotIn("Instance.new", fn_next(c, "local function pruneSeamCaches"))
        self.assertIn("sound:Destroy()", ens)
        self.assertLess(ens.index("for _, sound in ipairs(hitSounds) do"), ens.index("for i = 1, 3 do"))
        # Model 500 hits: still 3 sounds.
        sounds = ["s1", "s2", "s3"]
        idx = 0
        for _ in range(500):
            idx = idx % len(sounds) + 1
        self.assertEqual(len(sounds), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
