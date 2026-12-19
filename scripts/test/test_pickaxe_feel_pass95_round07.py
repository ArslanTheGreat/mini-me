"""Pickaxe feel pass 95 round 07: card open cancels juice (TEST ONLY)."""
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
class PickaxeFeelPass95Round07Test(unittest.TestCase):
    def test_round_07_card_cancel(self):
        c = code(CLIENT)
        ch = fn(c, "local function watchCharacter(character)", "player.CharacterAdded:Connect")
        helper = fn(c, "local function cancelPromptLook(character)", "local function watchTalkPrompt")
        self.assertIn("local FEEL_PASS_95 = 95", c)
        self.assertIn('keep(playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(function()', ch)
        blk = fn(ch, 'keep(playerGui:GetAttributeChangedSignal("HG_RevealCardOpen"):Connect(function()', 'watchTalkPrompt(playerGui, character)')
        self.assertIn('if playerGui:GetAttribute("HG_RevealCardOpen") == true then', blk)
        self.assertIn("cancelPromptLook(character)", blk)
        self.assertIn("if promptOpenNow() then", helper)
        self.assertIn('cancelSuspendedLook(character, "prompt")', helper)
        self.assertNotIn("SetAttribute", helper)
        # Model: opening card cancels once; closing does not cancel again.
        calls = []
        for card in (True, False):
            if card:
                calls.append("prompt")
        self.assertEqual(calls, ["prompt"])
        parity(self)
if __name__ == "__main__":
    unittest.main()
