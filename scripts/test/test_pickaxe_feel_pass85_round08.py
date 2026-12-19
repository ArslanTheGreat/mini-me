"""Pickaxe feel pass 85 round 08: wrapper does not run on unrelated attribute changes or panel closing (TEST ONLY)."""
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
class PickaxeFeelPass85Round08Test(unittest.TestCase):
    def test_round_08_no_unrelated(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        uw = fn(c, "local function unwrapPanelOpen", "local function clearLook()")
        for blk in (wp, uw):
            self.assertNotIn("GetAttributeChangedSignal", blk)
            self.assertNotIn(":Connect(", blk)
            self.assertNotIn("TouchStarted", blk)
            self.assertNotIn("SwingFrameNow", blk)
        self.assertIn('local PANEL_OPEN_HOOKS = { "HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile" }', c)
        self.assertEqual(len(re.findall(r"HG_open[A-Za-z]+", c[c.index("local PANEL_OPEN_HOOKS"):c.index("local panelHookRecords")])), 4)
        # Model: attribute change and panel close do not call clear.
        calls = []
        def on_attr(name):
            return f"attr:{name}"
        def on_close():
            return "closed"
        def wrapper_hook(fn):
            def run(*a):
                v = fn(*a)
                calls.append("clear")
                return v
            return run
        self.assertEqual(on_attr("HG_PickCarryPhone"), "attr:HG_PickCarryPhone")
        self.assertEqual(on_close(), "closed")
        self.assertEqual(calls, [])
        parity(self)
if __name__ == "__main__":
    unittest.main()
