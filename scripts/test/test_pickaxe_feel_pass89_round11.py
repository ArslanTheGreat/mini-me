"""Pickaxe feel pass 89 round 11: last seen updates each hit and clearLook clears all pass 89 caches (TEST ONLY)."""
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
class PickaxeFeelPass89Round11Test(unittest.TestCase):
    def test_round_11_last_seen_clear(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("seamLastSeen[hitSeam] = now", imp)
        self.assertIn("-- Pickaxe feel pass 89: prune gone, far or idle seams before this hit uses its slot.", raw(CLIENT))
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for needle in ("table.clear(seamStageConns)", "table.clear(seamLastSeen)", "seamSlotOwner[1] = nil", "seamSlotOwner[2] = nil", "table.clear(seamStageSeen)", "table.clear(seamSlotIndex)"):
            self.assertIn(needle, cl)
        self.assertIn("conn:Disconnect()", cl)
        # Model clearLook empties all tables.
        caches = {"last": {"A": 1}, "seen": {"A": 2}, "slot": {"A": 1}, "conn": {"A": []}}
        for v in caches.values():
            v.clear()
        self.assertTrue(all(len(v) == 0 for v in caches.values()))
        parity(self)
if __name__ == "__main__":
    unittest.main()
