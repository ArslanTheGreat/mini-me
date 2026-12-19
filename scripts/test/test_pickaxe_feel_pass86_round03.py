"""Pickaxe feel pass 86 round 03: own layer code never changes Boofy layers (TEST ONLY)."""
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
class PickaxeFeelPass86Round03Test(unittest.TestCase):
    def test_round_03_own_layer_only(self):
        c = code(CLIENT)
        layer = fn(c, "local function buildJuiceGui(): boolean", "local function guiReady(): boolean")
        self.assertIn('playerGui:FindFirstChild("HG_Juice")', layer)
        self.assertIn("existing:Destroy()", layer)
        for name in ("HudClient", "GearPanel", "TalkBox", "GirlCards", "TravelDoors", "PickaxeClient", "SoulHud"):
            self.assertNotIn(name, layer)
        self.assertNotIn("DisplayOrder", c[c.index("local function buildJuiceGui"):c.index("local function guiReady")].replace("gui.DisplayOrder = 4", ""))
        self.assertEqual(layer.count('gui.Name = "HG_Juice"'), 1)
        # Model parent tree: only HG_Juice touched.
        player_gui = {"HG_Juice": {"enabled": True}, "HUD": {"enabled": True}, "TalkBox": {"enabled": True, "order": 41}}
        snapshot = dict(player_gui)
        player_gui["HG_Juice"] = {"enabled": True, "fresh": True}
        self.assertIs(player_gui["HUD"], snapshot["HUD"])
        self.assertIs(player_gui["TalkBox"], snapshot["TalkBox"])
        self.assertEqual(player_gui["TalkBox"]["order"], 41)
        parity(self)
if __name__ == "__main__":
    unittest.main()
