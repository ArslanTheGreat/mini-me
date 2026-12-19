"""Pickaxe feel pass 92 round 19: ready print lists sound pool state and pass 92 (TEST ONLY)."""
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
class PickaxeFeelPass92Round19Test(unittest.TestCase):
    def test_round_19_ready_print(self):
        c = code(CLIENT)
        r = raw(CLIENT)
        self.assertIn("local FEEL_PASS_92 = 92", c)
        line = [l for l in r.splitlines() if "feel pass 92 ready" in l]
        self.assertEqual(len(line), 1)
        p = line[0]
        for bit in ("sound pool size 3", "built %d at ready", "root %s", "three pooled sounds reused", "stop before play", "one hit per click", "break knock once", "ore pitch", "silent bare hand and miss", "cleanup on unequip, tier swap, respawn, teleport, rejoin and GUI hide or destroy", "rare banner has no sound", "SOUND_PITCH_MIN", "SOUND_PITCH_MAX"):
            self.assertIn(bit, p)
        self.assertLess(c.index('print("[Juice] feel pass 91 ready'), c.index("feel pass 92 ready"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
