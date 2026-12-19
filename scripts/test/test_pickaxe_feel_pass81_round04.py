"""Pickaxe feel pass 81 round 04: Carry idle stage reports one before the clamped stage write (TEST ONLY)."""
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
class PickaxeFeelPass81Round04Test(unittest.TestCase):
    def test_round_04_carry_idle_stage_one(self):
        c = code(CARRY)
        s = fn(c, "local stageShown = tonumber(rawStage) or 1", "local bound = false")
        self.assertIn("if not swingingNow then", s)
        self.assertIn("stageShown = 1", s)
        self.assertIn('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))', s)
        self.assertLess(s.index("if not swingingNow then"), s.index('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))'))
        self.assertLess(s.index("stageShown = 1"), s.index('character:SetAttribute("HG_PickCarryStage", math.clamp(math.floor(stageShown), 1, 3))'))
        def shown(raw, swinging):
            stage = raw if isinstance(raw, int) and raw == raw else 1
            if not swinging:
                stage = 1
            return max(1, min(3, int(stage)))
        self.assertEqual(shown(3, True), 3)
        self.assertEqual(shown(3, False), 1)
        self.assertEqual(shown(2, False), 1)
        parity(self)
if __name__ == "__main__":
    unittest.main()
