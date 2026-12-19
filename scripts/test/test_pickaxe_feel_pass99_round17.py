"""Pickaxe feel pass 99 round 17: juice load reset clears old arc timing lean and tier before watch (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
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
class PickaxeFeelPass99Round17Test(unittest.TestCase):
    def test_round_17_juice_load(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        load = block(j, "releaseTool()\nclearLook()\ndisconnectAll()\nclearTouchMemory()", "if player.Character then\n\twatchCharacter")
        for line in ("releaseTool()", "clearLook()", "disconnectAll()", "clearTouchMemory()", "state.swingSlashDone = false", "state.nextSlash = 0", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.lastArcWall = nil", "state.tierKey = nil", "state.tierEpoch = (state.tierEpoch or 0) + 1", "state.impactTier = nil"):
            self.assertIn(line, load)
        self.assertLess(j.index("releaseTool()\nclearLook()\ndisconnectAll()\nclearTouchMemory()"), j.index("if player.Character then"))
        ca = block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving")
        self.assertIn("releaseTool()", ca)
        self.assertIn("clearLook()", ca)
        self.assertIn("disconnectAll()", ca)
        self.assertIn("task.wait(0.6)", ca)
        self.assertIn("if player.Character ~= character then", ca)
        self.assertIn("watchCharacter(character)", block(j, "player.CharacterAdded:Connect(function(character)", "Players.PlayerRemoving"))
        pr = block(j, "Players.PlayerRemoving:Connect(function(leaving)", 'print(string.format("[Juice] ready:')
        self.assertIn("releaseTool()", pr)
        self.assertIn("state.character = nil", pr)
        self.assertIn("clearLook()", pr)
        self.assertIn("close(state.remoteConnections)", pr)
        parity(self)
if __name__ == "__main__":
    unittest.main()
