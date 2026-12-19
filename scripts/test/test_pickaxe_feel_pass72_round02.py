"""Pickaxe feel pass 72 round 02: idle head up and behind (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
class PickaxeFeelPass72Round02Test(unittest.TestCase):
    def test_round_02_idle_head_dir(self) -> None:
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SHOULDER_HEAD_DIR = Vector3.new(0.08, 0.62, 0.78).Unit", c)
        self.assertNotIn("Vector3.new(0, 0.55, 1.32).Unit", c)
        self.assertIn("local shaftAxis = if okShaft and rawShaft then rawShaft else Vector3.new(0.08, 0.62, 0.78).Unit", c)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
