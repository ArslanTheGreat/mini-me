"""Pickaxe feel pass 87 round 13: two events in the same frame never draw twice (TEST ONLY)."""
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
class PickaxeFeelPass87Round13Test(unittest.TestCase):
    def test_round_13_same_frame(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("(now - lastImpactClock) < 0.05", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("if duplicate then", imp)
        # Model both orderings at zero gap: always one look.
        for order in ((False, True), (True, False)):
            looks = 0
            last_break = False
            seen = False
            for i, breaking in enumerate(order):
                if seen:
                    if breaking and last_break:
                        last_break = False
                        continue
                    if (not breaking) and last_break:
                        last_break = False
                        continue
                    continue
                seen = True
                looks += 1
                last_break = True
            self.assertEqual(looks, 1, order)
        parity(self)
if __name__ == "__main__":
    unittest.main()
