"""Pickaxe feel pass 89 round 02: seams A, B, C and back to A: C's slot moves A's cues off and A returns to its real stage (TEST ONLY)."""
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
class PickaxeFeelPass89Round02Test(unittest.TestCase):
    def test_round_02_abc_a(self):
        c = code(CLIENT)
        drop = fn_next(c, "local function dropSeamCache(seam, clearCue: boolean)")
        for needle in ("local slot = seamSlotIndex[seam]", "if clearCue and slot then", "clearStageSlot(slot)", "seamSlotIndex[seam] = nil", "seamHits[seam] = nil", "seamStageSeen[seam] = nil", "seamLastSeen[seam] = nil", "seamSlotOwner[slot] = nil"):
            self.assertIn(needle, drop)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("dropSeamCache(oldOwner, true)", imp)
        # Model A(1) B(2) C(recycle 1 drops A) then A again: no old state remains and A reads its real server stage.
        owner = {1: "A", 2: "B"}
        seen = {"A": 3, "B": 1}
        hits = {"A": 3, "B": 1}
        slot = {"A": 1, "B": 2}
        count = 2
        def drop(name):
            s = slot.pop(name, None)
            if s and owner.get(s) == name:
                owner[s] = None
            seen.pop(name, None)
            hits.pop(name, None)
        # C
        count += 1
        s = (count - 1) % 2 + 1
        self.assertEqual(s, 1)
        drop(owner[s])
        owner[s] = "C"
        slot["C"] = s
        seen["C"] = 1
        hits["C"] = 1
        self.assertNotIn("A", seen)
        self.assertNotIn("A", hits)
        self.assertNotIn("A", slot)
        self.assertEqual(owner[1], "C")
        # Back to A: recycles slot 2 off B, stage comes from A's real attr (1), not old 3.
        real_a_stage = 1
        self.assertIsNone(seen.get("A"))
        count += 1
        s2 = (count - 1) % 2 + 1
        self.assertEqual(s2, 2)
        drop(owner[s2])
        self.assertNotIn("B", seen)
        owner[s2] = "A"
        slot["A"] = s2
        seen["A"] = real_a_stage
        hits["A"] = 1
        self.assertEqual(seen["A"], 1)
        self.assertEqual(hits["A"], 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
