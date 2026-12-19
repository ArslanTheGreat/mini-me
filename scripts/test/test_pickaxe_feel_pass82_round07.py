"""Pickaxe feel pass 82 round 07: Carry adds no input listeners and keeps the shared swing attributes (TEST ONLY)."""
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
class PickaxeFeelPass82Round07Test(unittest.TestCase):
    def test_round_07_no_input_listeners(self):
        c = code(CARRY)
        for bad in ("InputBegan", "InputChanged", "InputEnded", "ContextActionService", "BindAction", "TouchStarted", "TouchMoved", "TouchEnded", "Tool.Activated", "Activated:Connect"):
            self.assertNotIn(bad, c)
        for need in ('PickaxeCarry.COMBO_PHASE_ATTR = "HG_ComboPhase"', 'PickaxeCarry.SWING_FRAME_ATTR = "HG_SwingFrameNow"'):
            self.assertIn(need, c)
        self.assertIn("[Carry] feel pass 82 ready:", CARRY.read_text(encoding="utf-8"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
