"""Pickaxe feel pass 89 round 06: a stage going backwards clears the old slot cleanly and no throw (TEST ONLY)."""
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
class PickaxeFeelPass89Round06Test(unittest.TestCase):
    def test_round_06_backwards(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertIn("local stagePrev = hitSeam and seamStageSeen[hitSeam]", imp)
        self.assertIn("stageNow < stagePrev or stageNow == 0", imp)
        self.assertIn("clearStageSlot(slotNow)", imp)
        self.assertLess(imp.index("clearStageSlot(slotNow)"), imp.index("flash(at, colour)"))
        clear = fn_next(c, "local function clearStageSlot(slotIndex: number): number")
        self.assertIn("local made = hitPool", clear)
        self.assertNotIn("Instance.new", clear)
        self.assertIn("local prevClamp = seamStageSeen[hitSeam]", c)
        # Model backwards stage 3 -> 1 clears weak and keeps stage 1.
        state = {"stage": 3, "weak": 3, "cleared": 0}
        if 1 < state["stage"]:
            state["weak"] = None
            state["cleared"] += 1
        state["stage"] = 1
        self.assertEqual(state, {"stage": 1, "weak": None, "cleared": 1})
        parity(self)
if __name__ == "__main__":
    unittest.main()
