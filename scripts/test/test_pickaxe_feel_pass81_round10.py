"""Pickaxe feel pass 81 round 10: clearLook resets the swing timing memory before clearing hit tables (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass81Round10Test(unittest.TestCase):
    def test_round_10_clear_look_timing(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearLook()", "local function pickNow()")
        for line in ("state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, cl)
        self.assertLess(cl.index("state.lastSwingFrame = nil"), cl.index("state.lastSwingWall = nil"))
        self.assertLess(cl.index("state.slashFrame = nil"), cl.index("table.clear(seamHits)"))
        self.assertIn("state.nextSlash = 0", cl)
        parity(self)
if __name__ == "__main__":
    unittest.main()
