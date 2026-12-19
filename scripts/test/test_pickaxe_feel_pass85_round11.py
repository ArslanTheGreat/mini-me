"""Pickaxe feel pass 85 round 11: token bump before cancel stops a late timer or tween from resurrecting a label (TEST ONLY)."""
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
def server_points(pick, hits_before, needed=None):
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
    if needed is not None:
        h = min(h, needed)
    return points
class PickaxeFeelPass85Round11Test(unittest.TestCase):
    def test_round_11_token_guard(self):
        c = code(CLIENT)
        cl = fn(c, "local function clearNumberPool", "local function watchPanelOpen")
        bump = cl.index("slot.token = (if type(slot.token) == \"number\" then slot.token else 0) + 1")
        self.assertLess(bump, cl.index("slot.tween:Cancel()"))
        self.assertLess(bump, cl.index("slot.labelTween:Cancel()"))
        self.assertIn('slot.label.Text = ""', cl)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("if slot.token == token and host and host.Parent then", fl)
        # Model: timer from old token sees mismatch and does nothing; new hit on same slot keeps its label.
        slot = {"token": 3, "visible": True, "text": "2"}
        old_token = 3
        slot["token"] += 1
        slot["visible"] = False
        slot["text"] = ""
        # late timer from old number
        if slot["token"] == old_token:
            slot["visible"] = True
        self.assertFalse(slot["visible"])
        self.assertEqual(slot["text"], "")
        # new hit reuses slot with token 5
        slot["token"] += 1
        new_token = slot["token"]
        slot["visible"] = True
        slot["text"] = "1"
        # late timer from cleared number still cannot resurrect
        if slot["token"] == old_token:
            slot["visible"] = False
        self.assertTrue(slot["visible"])
        self.assertEqual(slot["text"], "1")
        self.assertEqual(new_token, 5)
        parity(self)
if __name__ == "__main__":
    unittest.main()
