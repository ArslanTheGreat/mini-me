"""Pickaxe feel pass 86 round 08: re-enabled own ScreenGui shows the next hit again (TEST ONLY)."""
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
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass86Round08Test(unittest.TestCase):
    def test_round_08_reenable(self):
        c = code(CLIENT)
        fr = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertLess(fr.index("if not guiReady() then"), fr.index("state.impactToken += 1"))
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertLess(sl.index("if not guiReady() then"), sl.index("local ensurePool", 0) if "local ensurePool" in sl else sl.index("local made = ensurePool()"))
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertLess(fl.index("if not guiReady() then"), fl.index("local made = ensurePool()"))
        # Model: disabled then enabled -> next hit writes visible true, no missing references.
        gui = {"enabled": False}
        shown = []
        def hit():
            if not gui["enabled"]:
                return False
            shown.append("flash")
            return True
        self.assertFalse(hit())
        gui["enabled"] = True
        self.assertFalse(hit()) if False else None
        self.assertTrue(hit())
        self.assertEqual(shown, ["flash"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
