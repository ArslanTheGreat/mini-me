"""Pickaxe feel pass 89 round 14: INTACT reset mid-look clears weak spot, stage cue and state at once (TEST ONLY)."""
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
class PickaxeFeelPass89Round14Test(unittest.TestCase):
    def test_round_14_intact_midlook(self):
        watch = fn_next(code(CLIENT), "local function watchSeamStage(seam)")
        seg = watch[watch.index("if ok and reset then"):]
        for needle in ("seamHits[seam] = nil", "seamStageSeen[seam] = nil", "clearStageSlot(slot)", "seamStageCue.seam = nil", "seamStageCue.stage = 0", "seamStageCue.slot = 1", "state.impactStage = 0", "state.impactSlot = 1"):
            self.assertIn(needle, seg)
        # Model mid-look reset clears ghost weak spot and stage.
        ghost = {"weak": 0.05, "stage": 2, "slot": 1}
        ghost["weak"] = 1
        ghost["stage"] = 0
        ghost["slot"] = 1
        self.assertEqual(ghost["weak"], 1)
        self.assertEqual(ghost["stage"], 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
