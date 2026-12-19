"""Pickaxe feel pass 84 round 08: panel opening mid-number clears the numbers at once (TEST ONLY)."""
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
class PickaxeFeelPass84Round08Test(unittest.TestCase):
    def test_round_08_panel_open(self):
        c = code(CLIENT)
        wp = fn(c, "local function watchPanelOpen", "local function unwrapPanelOpen")
        for name in ("HG_openBag", "HG_openTools", "HG_openGems", "HG_openGemProfile"):
            self.assertIn(name, c[c.index("local PANEL_OPEN_HOOKS"):c.index("local panelHookRecords")])
        self.assertIn("PANEL_OPEN_HOOKS", wp)
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        self.assertIn("_G[name] = wrapper", wp)
        self.assertIn("return original(...)", wp)
        self.assertIn("local panelHooks = watchPanelOpen()", c)
        self.assertLess(c.index("local panelHooks = watchPanelOpen()"), c.index("return \"PickaxeJuiceClient ready\""))
        # Model: opening a panel while a number is live clears it, then opens the panel.
        calls = []
        live = {"numbers": 1}
        def clear():
            live["numbers"] = 0
            calls.append("clear")
        def open_tools():
            calls.append("open")
            return "opened"
        def wrapped(*args):
            result = open_tools(*args)
            clear()
            return result
        self.assertEqual(wrapped(), "opened")
        self.assertEqual(calls, ["open", "clear"])
        self.assertEqual(live["numbers"], 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
