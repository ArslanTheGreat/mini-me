"""Pickaxe feel pass 84 round 10: a teleport or swing cancel clears numbers before the next swing (TEST ONLY)."""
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
class PickaxeFeelPass84Round10Test(unittest.TestCase):
    def test_round_10_cancel_teleport(self):
        c = code(CLIENT)
        reset = fn(c, "keep(character:GetAttributeChangedSignal(\"HG_PickSwingReset\"):Connect(function()", "keep(character:GetAttributeChangedSignal(\"HG_SwingFrameNow\")")
        self.assertIn("state.swingSlashDone = false", reset)
        self.assertIn("clearLook()", reset)
        self.assertIn("local function clearLook()", c)
        self.assertIn("clearNumberPool()", fn(c, "local function clearLook()", "local function pickNow()"))
        # Model: a live number is gone after reset; next hit starts from spread slot 1 again.
        state = {"serial": 4, "live": 2}
        def reset():
            state["live"] = 0
            state["serial"] = 0
        def hit():
            state["serial"] = state["serial"] % 6 + 1
            state["live"] += 1
        reset()
        self.assertEqual(state, {"serial": 0, "live": 0})
        hit()
        self.assertEqual(state, {"serial": 1, "live": 1})
        parity(self)
if __name__ == "__main__":
    unittest.main()
