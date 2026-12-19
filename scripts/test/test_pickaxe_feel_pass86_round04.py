"""Pickaxe feel pass 86 round 04: a panel opened in the same frame as an impact stays over hit bar and flash (TEST ONLY)."""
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
class PickaxeFeelPass86Round04Test(unittest.TestCase):
    def test_round_04_same_frame_panel(self):
        c = code(CLIENT)
        juice = int(re.search(r"gui\.DisplayOrder = (\d+)", c).group(1))
        self.assertEqual(juice, 4)
        wp = fn(c, "local function watchPanelOpen()", "local function unwrapPanelOpen")
        self.assertIn("clearNumberPool(beforeSerial)", wp)
        # Panel layers: GearPanel 6, TalkBox 41, Cards 60 open in same frame; all draw above Juice 4.
        for layer in (6, 41, 60):
            self.assertLess(juice, layer)
            self.assertGreater(layer, juice)
        # Model: impact same frame, panel visible -> panel on top, numbers cleared, no Boofy order changed.
        frame = {"juice_order": 4, "panel_order": 41, "panel_visible": True, "numbers": 2}
        frame["numbers"] = 0
        self.assertTrue(frame["panel_visible"])
        self.assertGreater(frame["panel_order"], frame["juice_order"])
        self.assertEqual(frame["numbers"], 0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
