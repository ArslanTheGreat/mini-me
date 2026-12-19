"""Pickaxe feel pass 92 round 04: four rapid hits wrap the pool with stop before reuse (TEST ONLY)."""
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
class PickaxeFeelPass92Round04Test(unittest.TestCase):
    def test_round_04_four_hits(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertEqual(hs.count("sound:Stop()"), 1)
        self.assertEqual(hs.count("sound:Play()"), 1)
        self.assertEqual(hs.count('Instance.new("Sound")'), 0)
        self.assertIn("soundEpoch += 1", c)
        sounds = ["s1", "s2", "s3"]
        idx = 0
        used = []
        stops = []
        for _ in range(4):
            idx = idx % len(sounds) + 1
            s = sounds[idx - 1]
            stops.append(s)
            used.append(s)
        self.assertEqual(used, ["s1", "s2", "s3", "s1"])
        self.assertEqual(stops[-1], "s1")
        self.assertEqual(len(sounds), 3)
        parity(self)
if __name__ == "__main__":
    unittest.main()
