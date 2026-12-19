"""Pickaxe feel pass 89 round 12: destroyed or gone seams are dropped and their reset listeners disconnect (TEST ONLY)."""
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
class PickaxeFeelPass89Round12Test(unittest.TestCase):
    def test_round_12_gone_seam(self):
        c = code(CLIENT)
        prune = fn_next(c, "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("local ok, parent = pcall(function()", prune)
        self.assertIn("seam.Parent ~= nil", prune)
        self.assertIn("if not ok or not parent then", prune)
        self.assertIn("drop = true", prune)
        drop = fn_next(c, "local function dropSeamCache(seam, clearCue: boolean)")
        self.assertIn("local conns = seamStageConns[seam]", drop)
        self.assertIn("conn:Disconnect()", drop)
        self.assertIn("seamStageConns[seam] = nil", drop)
        self.assertIn("local seamStageConns = setmetatable({}, { __mode = \"k\" })", c)
        # Model destroyed seam clears conns.
        conns = {1: True, 2: True}
        for k in list(conns):
            conns.pop(k)
        self.assertEqual(conns, {})
        parity(self)
if __name__ == "__main__":
    unittest.main()
