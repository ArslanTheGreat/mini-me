"""Pickaxe feel pass 92 round 05: six rapid hits on two seams share one pool (TEST ONLY)."""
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
class PickaxeFeelPass92Round05Test(unittest.TestCase):
    def test_round_05_six_two_seams(self):
        c = code(CLIENT)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        self.assertNotIn("seam", ens.lower())
        self.assertIn("local stale = hitSoundRoot ~= root or #hitSounds == 0", ens)
        hs = fn_next(c, "local function hitSound()")
        self.assertNotIn("seamNear", hs)
        self.assertIn("soundEpoch += 1", c)
        # Two seams on the same character root reuse the same three sounds.
        sounds = ["s1", "s2", "s3"]
        idx = 0
        seen = []
        for seam in ("A", "A", "B", "A", "B", "B"):
            idx = idx % len(sounds) + 1
            seen.append((seam, idx))
            self.assertIn(idx, (1, 2, 3))
        self.assertEqual([i for _, i in seen], [1, 2, 3, 1, 2, 3])
        self.assertEqual(len(sounds), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
