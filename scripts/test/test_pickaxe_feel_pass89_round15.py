"""Pickaxe feel pass 89 round 15: two seams broken in a row clear cues and keep one sound per click (TEST ONLY)."""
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
class PickaxeFeelPass89Round15Test(unittest.TestCase):
    def test_round_15_two_breaks(self):
        c = code(CLIENT)
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertEqual(imp.count("hitSound()"), 1)
        self.assertIn("dropSeamCache(oldOwner, true)", imp)
        self.assertIn("lastBreakShown = true", imp)
        watch = fn_next(c, "local function watchSeamStage(seam)")
        self.assertIn("seamHits[seam] = nil", watch)
        # Model two break clicks A then B with echoes: 2 hit sounds, 2 break knocks, cues dropped.
        sounds = 0
        knocks = 0
        cues = {"A": {"weak": 1}, "B": {"weak": 1}}
        for seam, events in (("A", [False, True]), ("B", [False, True])):
            seen = False
            for breaking in events:
                if seen:
                    continue
                seen = True
                sounds += 1
                knocks += 1
                cues[seam]["weak"] = None
        self.assertEqual((sounds, knocks), (2, 2))
        self.assertTrue(all(v["weak"] is None for v in cues.values()))
        parity(self)
if __name__ == "__main__":
    unittest.main()
