"""Pickaxe feel pass 71 round 11: stage 3 centre cap (TEST ONLY)."""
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


class PickaxeFeelPass71Round11Test(unittest.TestCase):
    def test_round_11_break_center_stage(self) -> None:
        j = code(JUICE)
        self.assertIn("slashBreakCenterStage = 0.09,", j)
        c = code(CLIENT)
        slash = c[c.index("local function slash"):c.index("local function sparks")]
        for s in (
            "local breakCenterStage = math.clamp(finiteNumber(CONFIG.slashBreakCenterStage, 0.09), 0, 0.2)",
            "if stage >= 3 then",
            "breakCenter = math.min(breakCenter, breakCenterStage)",
        ):
            self.assertIn(s, slash)
        self.assertLess(slash.index("breakCenter = math.min(breakCenter, math.clamp(finiteNumber(CONFIG.slashBreakCenterMax, 0.10), 0, 0.2))"), slash.index("local breakCenterStage = math.clamp(finiteNumber(CONFIG.slashBreakCenterStage, 0.09), 0, 0.2)"))
        self.assertLess(slash.index("breakCenter = math.min(breakCenter, breakCenterStage)"), slash.index("arc.Size = Vector3.new(arc.Size.X, arc.Size.Y * (1 + centerBand * breakCenter), arc.Size.Z)"))
        self.assertEqual(JUICE.read_bytes(), JUICE_MAP.read_bytes())
        self.assertEqual(CLIENT.read_bytes(), CLIENT_MAP.read_bytes())


if __name__ == "__main__":
    unittest.main()
