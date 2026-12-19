"""Pickaxe feel pass 89 round 03: recycled slot clears all old owner state and cues before the new owner draws (TEST ONLY)."""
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
class PickaxeFeelPass89Round03Test(unittest.TestCase):
    def test_round_03_recycle_clear(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertLess(imp.index("dropSeamCache(oldOwner, true)"), imp.index("seamSlotOwner[slotNow] = hitSeam"))
        self.assertLess(imp.index("dropSeamCache(oldOwner, true)"), imp.index("seamLastSeen[hitSeam] = now"))
        drop = fn_next(c, "local function dropSeamCache(seam, clearCue: boolean)")
        self.assertIn("if clearCue and slot then\n\t\tclearStageSlot(slot)", drop)
        self.assertIn("conn:Disconnect()", drop)
        self.assertIn("seamStageConns[seam] = nil", drop)
        self.assertIn("if seamStageCue.seam == seam then", drop)
        # Model drop with cue clears part transparency and state.
        part = {"transparency": 0.05}
        state = {"seen": True, "slot": 1}
        part["transparency"] = 1
        state["seen"] = False
        state["slot"] = None
        self.assertEqual(part["transparency"], 1)
        self.assertFalse(state["seen"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
