"""Pickaxe feel pass 55 round 08: swing-start slash starts further forward (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
CARRY_MAP = ROOT / "projects/hidden-gems/Client/PickaxeCarry.luau"
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass55Round08Test(unittest.TestCase):
    def test_round_08_swing_slash_forward(self) -> None:
        self.assertIn("swingSlashForward = 0.18,", code(JUICE))
        head = code(CLIENT)
        head = head[head.index("local function pickaxeHeadPoint()"):head.index("local function swingSlash()")]
        for s in (
            "local swingForward = tonumber(CONFIG.swingSlashForward) or 0.18",
            "point = point + cf.LookVector * swingForward",
        ):
            self.assertIn(s, head)
        self.assertLess(head.index("point = point + cf.UpVector * swingLift"), head.index("point = point + cf.LookVector * swingForward"))
        self.assertLess(head.index("point = point + cf.LookVector * swingForward"), head.index("if point.X == point.X and point.Y == point.Y and point.Z == point.Z"))
        self.assertEqual(CARRY.read_bytes(), CARRY_MAP.read_bytes(), "BETA and map PickaxeCarry must match")
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
