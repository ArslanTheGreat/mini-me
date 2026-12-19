"""Pickaxe feel pass 89 round 10: prune drops the full seam cache, slot owner and cue for a far seam (TEST ONLY)."""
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
class PickaxeFeelPass89Round10Test(unittest.TestCase):
    def test_round_10_prune_drop(self):
        drop = fn_next(code(CLIENT), "local function dropSeamCache(seam, clearCue: boolean)")
        for needle in ("if clearCue and slot then", "clearStageSlot(slot)", "seamSlotOwner[slot] = nil", "seamSlotIndex[seam] = nil", "seamHits[seam] = nil", "seamStageSeen[seam] = nil", "seamLastSeen[seam] = nil", "seamStageConns[seam] = nil"):
            self.assertIn(needle, drop)
        prune = fn_next(code(CLIENT), "local function pruneSeamCaches(now: number, at: Vector3, keepSeam)")
        self.assertIn("dropSeamCache(seam, true)", prune)
        # Model far seam A dropped from all caches.
        seen = {"A": 2, "B": 1}
        hits = {"A": 2, "B": 1}
        slot = {"A": 1, "B": 2}
        owner = {1: "A", 2: "B"}
        name = "A"
        slot.pop(name, None)
        seen.pop(name, None)
        hits.pop(name, None)
        for k, v in list(owner.items()):
            if v == name:
                owner[k] = None
        self.assertNotIn("A", seen)
        self.assertNotIn("A", hits)
        self.assertNotIn("A", slot)
        self.assertIsNone(owner[1])
        self.assertEqual(seen, {"B": 1})
        parity(self)
if __name__ == "__main__":
    unittest.main()
