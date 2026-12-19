"""Pickaxe feel pass 92 round 20: rare banner has no sound and one Sound pool site (TEST ONLY)."""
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
class PickaxeFeelPass92Round20Test(unittest.TestCase):
    def test_round_20_banner_silent(self):
        c = code(CLIENT)
        r = raw(CLIENT)
        self.assertEqual(c.count('Instance.new("Sound")'), 1)
        banner = fn(c, "local function showBanner(text: string)", "local function onCorePop")
        for bad in ("Sound", ":Play(", "SoundId"):
            self.assertNotIn(bad, banner)
        pop = fn_next(c, "local function onCorePop(at, _rank)")
        self.assertNotIn("Sound", pop)
        self.assertNotIn(":Play(", pop)
        self.assertIn("rare banner has no sound", r)
        self.assertIn("soundPitch(value: number)", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
