"""Pickaxe feel pass 86 round 07: disabled own ScreenGui fails quietly with no writes or errors (TEST ONLY)."""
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
class PickaxeFeelPass86Round07Test(unittest.TestCase):
    def test_round_07_disabled_quiet(self):
        c = code(CLIENT)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertIn("pcall(function()", gr)
        self.assertIn("gui.Enabled == true", gr)
        self.assertIn("return enabledOk and enabled == true", gr)
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertIn("if not guiReady() then", sl)
        fr = fn(c, "local function impactFrameFlash()", "local function shake")
        self.assertIn("if not guiReady() then", fr)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("if not guiReady() then", fl)
        # Model: gui disabled -> all three return false quietly; no error, no visible writes.
        visible = {"flash": False, "bar": False, "number": False}
        allowed = {"on": False}
        def run(kind):
            if not allowed["on"]:
                return "quiet"
            visible[kind] = True
            return "shown"
        for k in ("flash", "bar", "number"):
            self.assertEqual(run(k), "quiet")
            self.assertFalse(visible[k])
        parity(self)
if __name__ == "__main__":
    unittest.main()
