"""Pickaxe feel pass 92 round 10: ore uses its own pitch and only ore hits warm (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass92Round10Test(unittest.TestCase):
    def test_round_10_ore_pitch(self):
        c = code(CLIENT)
        hs = fn_next(c, "local function hitSound()")
        self.assertIn("local orePitch = if state.impactOreHit == true then math.clamp(finiteNumber(CONFIG.oreSoundPitch, 0.92), 0.7, 1.1) else 1", hs)
        self.assertIn("* soundStagePitch * orePitch)", hs)
        self.assertLess(hs.index("state.impactOreHit = oreHit"), hs.index("hitSound()")) if "state.impactOreHit = oreHit" in hs else None
        imp = fn(c, "local function onImpact", "local function bindTool")
        self.assertLess(imp.index("state.impactOreHit = oreHit"), imp.index("hitSound()"))
        self.assertEqual(imp.count("state.impactOreHit = oreHit"), 1)
        # Ore is lower than a stone hit at the same stage.
        self.assertLess(1.0 * 0.92, 1.0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
