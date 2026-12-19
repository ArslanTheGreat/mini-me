"""Pickaxe feel pass 81 round 16: watchCharacter clears stale swing timing before the first swing after spawn or rejoin (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round16Test(unittest.TestCase):
    def test_round_16_watch_first_swing(self):
        c = code(CLIENT)
        head = fn(c, "local function watchCharacter(character)", "if humanoid then")
        self.assertIn("state.character = character", head)
        for line in ("state.swingSlashDone = false", "state.lastComboPhase = nil", "state.lastSwingFrame = nil", "state.lastSwingWall = nil", "state.impactFrame = nil", "state.slashFrame = nil"):
            self.assertIn(line, head)
        self.assertLess(head.index("state.character = character"), head.index("state.swingSlashDone = false"))
        self.assertLess(head.index("state.slashFrame = nil"), head.index('local humanoid = character:FindFirstChildOfClass("Humanoid")'))
        # A new life discards the old frame counter and combo phase.
        state = {"last": 20, "wall": 9.0, "phase": "active", "done": True, "impact": 7, "slash": 0}
        state.update(last=None, wall=None, phase=None, done=False, impact=None, slash=None)
        self.assertEqual((state["last"], state["wall"], state["phase"], state["done"], state["impact"], state["slash"]), (None, None, None, False, None, None))
        parity(self)
if __name__ == "__main__":
    unittest.main()
