"""Pickaxe feel pass 86 round 02: HG_Juice display order stays under Boofy HUD, menus, talk box and card panel (TEST ONLY)."""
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
class PickaxeFeelPass86Round02Test(unittest.TestCase):
    def test_round_02_order_under_boofy(self):
        c = code(CLIENT)
        m = re.search(r"gui\.DisplayOrder = (\d+)", c)
        self.assertIsNotNone(m)
        juice = int(m.group(1))
        self.assertEqual(juice, 4)
        def order(path, pattern):
            s = code(path)
            mm = re.search(pattern, s)
            return int(mm.group(1)) if mm else None
        hud = order(BETA / "client/HudClient.luau", r"bar\.DisplayOrder = (\d+)")
        gear = order(BETA / "client/GearPanel.luau", r"gui\.DisplayOrder = (\d+)")
        pick = order(BETA / "client/PickaxeClient.luau", r"hud\.DisplayOrder = (\d+)")
        talk = order(BETA / "client/TalkBox.luau", r"screen\.DisplayOrder = (\d+)")
        doors = order(BETA / "client/TravelDoorsClient.luau", r"promptGui\.DisplayOrder = (\d+)")
        cards = order(BETA / "client/GirlCardsClient.luau", r"gui\.DisplayOrder = if .* then (\d+) else 0")
        self.assertEqual(hud, 5)
        self.assertEqual(gear, 6)
        self.assertEqual(pick, 7)
        self.assertEqual(talk, 41)
        self.assertEqual(doors, 55)
        self.assertEqual(cards, 60)
        for name, layer in (("HUD", hud), ("Gear", gear), ("Pick", pick), ("TalkBox", talk), ("Doors", doors), ("Cards", cards)):
            self.assertLess(juice, layer, name)
        parity(self)
if __name__ == "__main__":
    unittest.main()
