"""Pickaxe feel pass 88 round 14: leaving a seam on a miss clears its active stage cue and state (TEST ONLY)."""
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
class PickaxeFeelPass88Round14Test(unittest.TestCase):
    def test_round_14_leave_clear(self):
        c = code(CLIENT)
        self.assertIn("local function clearActiveSeamCue()", c)
        helper = fn(c, "local function clearActiveSeamCue()", "local function slash")
        self.assertIn("seamHits[seamStageCue.seam] = nil", helper)
        self.assertIn("seamStageSeen[seamStageCue.seam] = nil", helper)
        self.assertIn("clearStageSlot(seamStageCue.slot or 1)", helper)
        self.assertIn("state.impactStage = 0", helper)
        imp = fn(c, "local function onImpact", "local function bindTool")
        guard = 'if hitSeam == nil and _tier ~= "ore" then'
        self.assertIn("clearActiveSeamCue()", imp[imp.index(guard):imp.index(guard) + 80])
        self.assertLess(imp.index(guard), imp.index("flash(at, colour)"))
        # Model leaving seam clears active state.
        cue = {"seam": "A", "stage": 2, "slot": 1}
        seen = {"A": 2}
        seen.pop(cue["seam"], None)
        cue.update({"seam": None, "stage": 0, "slot": 1})
        self.assertEqual(cue, {"seam": None, "stage": 0, "slot": 1})
        self.assertEqual(seen, {})
        parity(self)
if __name__ == "__main__":
    unittest.main()
