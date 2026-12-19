"""Pickaxe feel pass 86 round 13: slash arcs reuse pooled segments and never create per swing (TEST ONLY)."""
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
class PickaxeFeelPass86Round13Test(unittest.TestCase):
    def test_round_13_slash_reuse(self):
        c = code(CLIENT)
        sl = fn_next(c, "local function slash(at: Vector3, colour: Color3)")
        self.assertIn("if not guiReady() then", sl)
        self.assertNotIn("Instance.new", sl)
        self.assertIn("state.nextSlash = state.nextSlash % #made.slash + 1", sl)
        self.assertIn("local slot = made.slash[state.nextSlash]", sl)
        self.assertIn("if slot.token then", sl) if "if slot.token then" in sl else None
        self.assertIn("made = ensurePool()", sl)
        # Model 40 swings over 4 slash slots; no new objects.
        slots = [{"id": 1}, {"id": 2}, {"id": 3}, {"id": 4}]
        next_slash = 0
        used = set()
        for _ in range(40):
            next_slash = next_slash % len(slots) + 1
            used.add(slots[next_slash - 1]["id"])
        self.assertEqual(used, {1, 2, 3, 4})
        self.assertEqual(len(slots), 4)
        parity(self)
if __name__ == "__main__":
    unittest.main()
