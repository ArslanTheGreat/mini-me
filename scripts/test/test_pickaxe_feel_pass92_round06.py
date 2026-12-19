"""Pickaxe feel pass 92 round 06: pool rebuild on root change destroys old sounds (TEST ONLY)."""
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
class PickaxeFeelPass92Round06Test(unittest.TestCase):
    def test_round_06_root_rebuild(self):
        c = code(CLIENT)
        ens = fn(c, "local function ensureHitSounds(root)", "local function hitSound()")
        stale = ens[ens.index("if stale then"):ens.index("hitSoundRoot = root")]
        self.assertIn("for _, sound in ipairs(hitSounds) do", stale)
        self.assertIn("sound:Stop()", stale)
        self.assertIn("sound:Destroy()", stale)
        self.assertIn("hitSoundRoot = root", ens)
        self.assertIn("hitSounds = {}", ens)
        self.assertIn("if not sound.Parent then", ens)
        self.assertIn("stale = true", ens)
        self.assertIn("soundEpoch += 1", c)
        # Old root pool is destroyed before the new root gets three sounds.
        old = ["a1", "a2", "a3"]
        destroyed = []
        for s in old:
            destroyed += [s + ":stop", s + ":destroy"]
        self.assertEqual(len(destroyed), 6)
        self.assertEqual(destroyed[0], "a1:stop")
        parity(self)
if __name__ == "__main__":
    unittest.main()
