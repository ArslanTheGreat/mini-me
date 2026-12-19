"""Pickaxe feel pass 85 round 10: clearNumberPool keeps a newer same-frame number (TEST ONLY)."""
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
class PickaxeFeelPass85Round10Test(unittest.TestCase):
    def test_round_10_keep_newer(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        self.assertIn("local cutoff = tonumber(beforeSerial)", cl)
        self.assertIn("if cutoff ~= nil and type(slot.serial) == \"number\" and slot.serial > cutoff then", cl)
        self.assertIn("kept += 1", cl)
        self.assertIn("slot.serial = nil", cl)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("slot.serial = state.numberSerial", fl)
        # Slots: serial 4 old, serial 5 newer hit in same frame before panel opened at serial 4. Keep 5, clear 4.
        slots = [{"serial": 4, "token": 1, "parked": False}, {"serial": 5, "token": 1, "parked": False}]
        def clear(before):
            kept = 0
            cleared = 0
            for s in slots:
                if isinstance(s.get("serial"), int) and s["serial"] > before:
                    kept += 1
                else:
                    s["token"] += 1
                    s["parked"] = True
                    s["serial"] = None
                    cleared += 1
            return cleared, kept
        self.assertEqual(clear(4), (1, 1))
        self.assertEqual(slots[0]["parked"], True)
        self.assertEqual(slots[1]["parked"], False)
        self.assertEqual(slots[1]["token"], 1)
        self.assertEqual(slots[1]["serial"], 5)
        parity(self)
if __name__ == "__main__":
    unittest.main()
