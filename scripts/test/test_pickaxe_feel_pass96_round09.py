"""Pickaxe feel pass 96 round 09: rejoin bind path attaches and binds carry once with clean state (TEST ONLY)."""
from __future__ import annotations
import math, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
PHYS = BETA / "server/PhysicalMining.luau"
MINE = BETA / "server/MiningService.luau"
HUD = MAP / "Client/HUD.luau"
SAVE = BETA / "server/Save.luau"
MOTION = BETA / "client/WorldMotionClient.luau"
MINE_CLIENT = BETA / "client/MineLifeClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass96Round09Test(unittest.TestCase):
    def test_round_09_rejoin_bind(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_96", ct)
        self.assertIn("FEEL_PASS_96", jt)
        b = block(c, "local function attachInCharacter", "player.CharacterRemoving:Connect")
        self.assertIn("PickaxeCarry.attach(child, character)", b)
        self.assertIn('ToolId") == "pickaxe"', b)
        self.assertIn("PickaxeCarry.reset()", c[c.index("player.CharacterAdded:Connect(function()"):c.index("local ok, loadErr")])
        a = nblock(c, "function PickaxeCarry.attach(tool, character)")
        self.assertIn("local st = {", a)
        self.assertIn("state = st", a)
        pos = c.index("st.suspended = ridingNow(character)")
        self.assertLess(c.rindex("state = st", 0, pos), pos)
        self.assertIn("return state", a)
        parity(self)
if __name__ == "__main__":
    unittest.main()
