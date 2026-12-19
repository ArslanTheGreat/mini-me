"""Pickaxe feel pass 89 round 08: seam cache prune checks gone, idle past 20 s and far past 40 studs (TEST ONLY)."""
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
class PickaxeFeelPass89Round08Test(unittest.TestCase):
    def test_round_08_prune_rules(self):
        c = code(CLIENT)
        self.assertIn("local SEAM_CACHE_SECONDS = 20", c)
        self.assertIn("local SEAM_CACHE_RANGE = 40", c)
        self.assertIn("local seamLastSeen = setmetatable({}, { __mode = \"k\" })", c)
        prune = fn_next(c, "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("for seam, seen in pairs(seamLastSeen) do", prune)
        self.assertIn("seam.Parent ~= nil", prune)
        self.assertIn("(stamp - seen) > SEAM_CACHE_SECONDS", prune)
        self.assertIn("(pos - at).Magnitude > SEAM_CACHE_RANGE", prune)
        self.assertIn("dropSeamCache(seam, true)", prune)
        # Model prune decision.
        def drop(gone=False, age=0, dist=0):
            return gone or age > 20 or dist > 40
        self.assertTrue(drop(gone=True))
        self.assertTrue(drop(age=21))
        self.assertFalse(drop(age=20))
        self.assertTrue(drop(dist=41))
        self.assertFalse(drop(dist=40))
        parity(self)
if __name__ == "__main__":
    unittest.main()
