"""Pickaxe feel pass 91 round 17: all helpers are called (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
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
class Pass91Round17(unittest.TestCase):
    def test_round_17(self):
        carry = code(CARRY)
        client = code(CLIENT)
        for name, text in (("Carry", carry), ("Client", client)):
            defs = re.findall(r"(?:local\s+)?function\s+([A-Za-z0-9_.:]+)\s*\(", text)
            self.assertTrue(defs, name)
            for full in defs:
                base = full.split(".")[-1].split(":")[-1]
                uses = len(re.findall(r"(?<![A-Za-z0-9_])" + re.escape(base) + r"\b", text))
                self.assertGreaterEqual(uses, 2, name + " helper not called: " + full)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", carry)
        self.assertIn("local FEEL_PASS_91 = 91", client)
if __name__ == "__main__":
    unittest.main()
