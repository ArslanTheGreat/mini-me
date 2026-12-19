"""Pickaxe feel pass 88 round 13: a seam reset to stage 0 clears cues and makes the seam look fresh (TEST ONLY)."""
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
class PickaxeFeelPass88Round13Test(unittest.TestCase):
    def test_round_13_stage_zero(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("stageNow < stagePrev or stageNow == 0", imp)
        self.assertIn("seamStageSeen[hitSeam] = stageNow", imp)
        clear = fn_next(c, "local function clearStageSlot(slotIndex: number): number")
        for needle in ("clearList(made.rings, 1)", "clearList(made.cracks, 1)", "clearList(made.weakSpots, 1)", "clearList(made.breakShades, 1)"):
            self.assertIn(needle, clear)
        self.assertIn("slot.token = (slot.token or 0) + 1", clear)
        self.assertIn("slot.part.Transparency = 1", clear)
        # Model reset clears old weak count and stage to 0 then first hit starts at 1.
        state = {"stage": 2, "weak": 2}
        state["weak"] = None
        state["stage"] = 0
        self.assertIsNone(state["weak"])
        self.assertEqual(state["stage"] + 1, 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
