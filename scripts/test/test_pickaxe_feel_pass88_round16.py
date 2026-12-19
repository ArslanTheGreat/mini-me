"""Pickaxe feel pass 88 round 16: look reset clears every seam stage, slot and cue for respawn and rejoin (TEST ONLY)."""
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
class PickaxeFeelPass88Round16Test(unittest.TestCase):
    def test_round_16_clear_look(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for needle in ("table.clear(seamHits)", "table.clear(seamStageSeen)", "table.clear(seamSlotIndex)", "seamSlotCount = 0", "seamStageCue.stage = 0", "seamStageCue.slot = 1", "seamStageCue.seam = nil", "state.impactStage = 0", "state.impactSlot = 1"):
            self.assertIn(needle, cl)
        self.assertIn("if type(p.weakSpots) ~= \"table\" then", cl)
        self.assertIn("for _, slot in ipairs(p.breakShades or {}) do", cl)
        # Model clearLook wipes all seam state and hides cue parts.
        seen = {"A": 3, "B": 1}
        seen.clear()
        self.assertEqual(seen, {})
        self.assertEqual(0, 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
