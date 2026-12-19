"""Pickaxe feel pass 89 round 09: prune runs on each Impact before slot use and keeps the current seam (TEST ONLY)."""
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
class PickaxeFeelPass89Round09Test(unittest.TestCase):
    def test_round_09_prune_call(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("pruneSeamCaches(now, at, hitSeam)", imp)
        self.assertLess(imp.index("pruneSeamCaches(now, at, hitSeam)"), imp.index("local slotNow = 1"))
        self.assertLess(imp.index("pruneSeamCaches(now, at, hitSeam)"), imp.index("seamLastSeen[hitSeam] = now"))
        prune = fn_next(code(CLIENT), "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("if seam ~= keepSeam then", prune)
        self.assertIn("local stamp = tonumber(now) or 0", prune)
        parity(self)
if __name__ == "__main__":
    unittest.main()
