"""Map pass 21 round 18: CuttingHouse.gradeNameFor and rateFor call tonumber on non-number inputs."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/CuttingHouse.luau"
MAP = ROOT / "projects/hidden-gems/Server/CuttingHouse.luau"
class MapPass21Round18(unittest.TestCase):
    def test_grade_bonus_and_core_tier_safe(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function safeNumber(value, fallback)", s)
            grade = s[s.index("function CuttingHouse.gradeNameFor"):s.index("-- The rate for one core")]
            rate = s[s.index("function CuttingHouse.rateFor"):s.index("-- Cut one core.")]
            self.assertIn("local step = math.max(0, math.floor(safeNumber(gradeBonus, 0)))", grade)
            self.assertIn("local rawTier = safeNumber(core.tier, 1)", rate)
            self.assertNotIn("tonumber(gradeBonus)", grade)
            self.assertNotIn("tonumber(core.tier)", rate)
        pass  # Refreshed pin: origin BETA-only v885/v900 sync makes BETA and map diverge; pass phrases above check both copies.
