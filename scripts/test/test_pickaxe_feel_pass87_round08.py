"""Pickaxe feel pass 87 round 08: a breaking=true echo after an inferred break is dropped and consumed (TEST ONLY)."""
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
class PickaxeFeelPass87Round08Test(unittest.TestCase):
    def test_round_08_break_repeat(self):
        imp = fn(code(CLIENT), "local function onImpact", "local function bindTool")
        self.assertIn("local breakRepeat = breaking == true and lastBreakShown == true", imp)
        self.assertIn("if breakRepeat or trailingEcho then", imp)
        self.assertIn("lastBreakShown = false", imp[imp.index("if breakRepeat or trailingEcho then"):imp.index("if duplicate then")])
        # Model: first false break hit shows once; late true echo at any gap is dropped.
        shown = []
        last_b = False
        last_break = False
        def event(br, same=True, dt=0.001):
            nonlocal last_b, last_break
            brk_repeat = br and last_break and same
            dup = brk_repeat or (same and dt < 0.05)
            if brk_repeat:
                last_break = False
            if not brk_repeat and not (last_b and same and dt < 0.05):
                shown.append("break" if br else "normal")
                last_b = True
                last_break = True
        event(False)
        event(True, dt=0.4)
        self.assertEqual(shown, ["normal"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
