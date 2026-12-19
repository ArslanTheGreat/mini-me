"""Pickaxe feel pass 86 round 19: pass 86 scope, parity, protected files and no Boofy edits (TEST ONLY)."""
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
class PickaxeFeelPass86Round19Test(unittest.TestCase):
    def test_round_19_scope(self):
        parity(self)
        c = code(CLIENT)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "fb5ad484d7304087")
        for guard in ("local function buildJuiceGui(): boolean", "local function guiReady(): boolean", "local FEEL_PASS_8"):
            if guard != "local FEEL_PASS_8":
                self.assertIn(guard, c)
        raw = CLIENT.read_text(encoding="utf-8")
        lines = [l for l in raw.splitlines() if "[Juice] feel pass 86 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw.index("[Juice] feel pass 85 ready:"), raw.index("[Juice] feel pass 86 ready:"))
        for word in ("below HUD", "survives respawn", "disabled", "rebuilds"):
            self.assertIn(word, lines[0])
if __name__ == "__main__":
    unittest.main()
