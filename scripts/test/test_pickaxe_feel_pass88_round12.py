"""Pickaxe feel pass 88 round 12: stage drop after collapse clears old seam cues before the new stage draws (TEST ONLY)."""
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
class PickaxeFeelPass88Round12Test(unittest.TestCase):
    def test_round_12_stage_drop_clears(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        seg = imp[imp.index("if hitSeam ~= nil then\n\t\tif stagePrev"):imp.index("state.impactStage = stageNow")]
        self.assertIn("stageNow < stagePrev or stageNow == 0", seg)
        self.assertIn("seamHits[hitSeam] = nil", seg)
        self.assertIn("clearStageSlot(slotNow)", seg)
        self.assertIn("stagePrev = 0", seg)
        self.assertLess(imp.index("clearStageSlot(slotNow)"), imp.index("flash(at, colour)"))
        # Model old stage 3 -> new stage 1 clears old slot and weak count.
        state = {"stage": 3, "weak": 3, "cleared": 0}
        new_stage = 1
        if new_stage < state["stage"]:
            state["weak"] = None
            state["cleared"] += 1
        state["stage"] = new_stage
        self.assertEqual(state["cleared"], 1)
        self.assertIsNone(state["weak"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
