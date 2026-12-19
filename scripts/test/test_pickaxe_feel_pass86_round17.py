"""Pickaxe feel pass 86 round 17: hidden GUI checks are pcall guarded at every write entry (TEST ONLY)."""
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
class PickaxeFeelPass86Round17Test(unittest.TestCase):
    def test_round_17_pcall_entry(self):
        c = code(CLIENT)
        gr = fn_next(c, "local function guiReady(): boolean")
        self.assertGreaterEqual(gr.count("pcall(function()"), 2)
        self.assertIn("local aliveOk, alive = pcall(function()", gr)
        self.assertIn("local enabledOk, enabled = pcall(function()", gr)
        for start in ("local function slash(at: Vector3, colour: Color3)", "local function impactFrameFlash()", "local function floatNumber"):
            block = fn_next(c, start)
            self.assertEqual(block.count("if not guiReady() then"), 1, start)
            self.assertLess(block.index("if not guiReady() then"), block.index("ensurePool()") if "ensurePool()" in block else block.index("state.impactToken") if "state.impactToken" in block else len(block), start)
        parity(self)
if __name__ == "__main__":
    unittest.main()
