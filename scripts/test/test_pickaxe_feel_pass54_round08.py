"""Pickaxe feel pass 54 round 08: swing-start slash sits to the swing side (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JUICE_MAP = ROOT / "projects/hidden-gems/Shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
CLIENT_MAP = ROOT / "projects/hidden-gems/Client/PickaxeJuiceClient.luau"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class PickaxeFeelPass54Round08Test(unittest.TestCase):
    def test_round_08_swing_slash_stage_side(self) -> None:
        self.assertIn("swingSlashSide = 0.28,", code(JUICE))
        head = code(CLIENT)
        head = head[head.index("local function pickaxeHeadPoint()"):head.index("local function swingSlash()")]
        for s in (
            'local rawStage = character:GetAttribute("HG_ImpactStage") or character:GetAttribute("HG_ComboStage") or 1',
            "local swingSide = tonumber(CONFIG.swingSlashSide) or 0.28",
            "point = point + cf.RightVector * (side * swingSide)",
            "if point.X == point.X and point.Y == point.Y and point.Z == point.Z",
        ):
            self.assertIn(s, head)
        self.assertLess(head.index("cf:PointToWorldSpace(Vector3.new(0, 1.2, -2.0))"), head.index("point = point + cf.RightVector * (side * swingSide)"))
        self.assertLess(head.index("point = point + cf.RightVector * (side * swingSide)"), head.index("if point.X == point.X and point.Y == point.Y and point.Z == point.Z"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes(), "BETA and map PickaxeJuice must match")
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes(), "BETA and map PickaxeJuiceClient must match")


if __name__ == "__main__":
    unittest.main()
