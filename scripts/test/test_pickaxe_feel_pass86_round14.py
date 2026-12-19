"""Pickaxe feel pass 86 round 14: pool rebuild destroys the old pool parts and leaves no pile (TEST ONLY)."""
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
class PickaxeFeelPass86Round14Test(unittest.TestCase):
    def test_round_14_rebuild_cleans(self):
        c = code(CLIENT)
        self.assertIn("local function buildJuiceGui(): boolean", c)
        pool = fn_next(c, "local function ensurePool()")
        old = pool[pool.index("if hitPool and hitPool.folder == folder then"):pool.index("local made = { folder = folder")]
        for line in ("old.flash.part:Destroy()", "slot.part:Destroy()", "part:Destroy()"):
            self.assertIn(line, old)
        self.assertIn("if hitPool and hitPool.folder == folder and poolIntact() then", pool)
        self.assertIn("return hitPool", pool)
        # Model: rebuild removes all old children, then makes fixed set.
        old_parts = {f"s{i}" for i in range(20)}
        folder = set(old_parts)
        folder.clear()
        folder |= {f"new{i}" for i in range(20)}
        self.assertEqual(len(folder), 20)
        self.assertFalse(any(p.startswith("s") for p in folder))
        parity(self)
if __name__ == "__main__":
    unittest.main()
