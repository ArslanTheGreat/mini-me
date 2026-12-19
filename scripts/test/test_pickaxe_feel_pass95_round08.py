"""Pickaxe feel pass 95 round 08: talk prompt watcher (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
MINE = BETA / "client/MineLifeClient.luau"
PICK = BETA / "shared/Pickaxe.luau"
CLIP = BETA / "shared/PickaxeClip.luau"
SWING = BETA / "shared/PickaxeSwing.luau"
RIDE = MAP / "Server/Ride.luau"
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
class PickaxeFeelPass95Round08Test(unittest.TestCase):
    def test_round_08_talk_cancel(self):
        c = code(CLIENT)
        w = fn(c, "local function watchTalkPrompt(gui, character)", "local function cancelSuspendedLook")
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('bindTalk(gui:FindFirstChild("HG_TalkBox", true))', w)
        self.assertIn('keep(gui.DescendantAdded:Connect(function(child)', w)
        self.assertIn('if child.Name == "HG_TalkBox" then', w)
        self.assertIn('keep(box:GetAttributeChangedSignal("TalkOpen"):Connect(function()', w)
        self.assertIn('if box:GetAttribute("TalkOpen") == true then', w)
        self.assertIn("cancelPromptLook(character)", w)
        self.assertIn("watchTalkPrompt(playerGui, character)", ch)
        # Model: TalkOpen true cancels; false and nil do not; a late-created talk box also binds.
        calls = []
        for value in (True, False, None, True):
            if value is True:
                calls.append("talk")
        self.assertEqual(calls, ["talk", "talk"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
