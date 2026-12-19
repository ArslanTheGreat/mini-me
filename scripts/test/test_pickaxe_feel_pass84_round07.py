"""Pickaxe feel pass 84 round 07: cleanup clears every pooled number and hides labels (TEST ONLY)."""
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
def server_points(pick, hits_before):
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
    return points
class PickaxeFeelPass84Round07Test(unittest.TestCase):
    def test_round_07_cleanup(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        self.assertIn("slot.tween:Cancel()", cl)
        self.assertIn("slot.labelTween:Cancel()", cl)
        self.assertIn("slot.token = (if type(slot.token) == \"number\" then slot.token else 0) + 1", cl)
        self.assertIn("slot.part.CFrame = PARK", cl)
        self.assertIn("slot.label.TextTransparency = 1", cl)
        self.assertIn("slot.label.TextStrokeTransparency = 1", cl)
        self.assertIn("slot.billboard.Enabled = false", cl)
        self.assertIn("state.numberSerial = 0", cl)
        look = fn(c, "local function clearLook()", "local function pickNow()")
        self.assertIn("clearNumberPool()", look)
        self.assertLess(look.index("clearBanner()"), look.index("clearNumberPool()"))
        self.assertIn("slot.label.TextTransparency = 1", look)
        parity(self)
if __name__ == "__main__":
    unittest.main()
