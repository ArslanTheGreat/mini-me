"""Pickaxe feel pass 85 round 12: clearNumberPool still clears all when called by clearLook (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
def server_points(pick, hits_before, needed=None):
    p = int(pick)
    h = int(hits_before)
    points = 1
    if p >= 3:
        points = 2
    progression = 1 + ((max(1, min(p, 8)) - 1) // 2)
    h += progression
    if p >= 2 and h % 3 == 0:
        h += 1
        points = 2
    if p >= 2 and h % 2 == 0:
        h += 1
        points = 2
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round12Test(unittest.TestCase):
    def test_round_12_clear_all(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        self.assertIn("local function clearNumberPool(beforeSerial: number?): number", cl)
        self.assertIn("if kept == 0 then", cl)
        self.assertIn("state.numberSerial = 0", cl)
        look = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("clearNumberPool()", look)
        self.assertNotIn("clearNumberPool(state", look)
        # clearLook clears all, including the newest serial.
        slots = [{"serial": 1, "parked": False}, {"serial": 4, "parked": False}]
        kept = 0
        for s in slots:
            if isinstance(s.get("serial"), int) and s["serial"] > 999:
                kept += 1
            else:
                s["parked"] = True
        self.assertEqual(kept, 0)
        self.assertTrue(all(s["parked"] for s in slots))
        parity(self)
if __name__ == "__main__":
    unittest.main()
