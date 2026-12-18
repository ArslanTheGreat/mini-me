"""Map pass 23 round 6: GemkinMine.swingCycle multiplies raw Speed, so a missing or non-number Speed errors the swing beat."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass23Round6(unittest.TestCase):
    def test_swing_cycle_speed_guard(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('local rawSpeed = statsRow.Speed', s)
        self.assertIn('local speed = if type(rawSpeed) == "number" and rawSpeed == rawSpeed and rawSpeed ~= math.huge and rawSpeed ~= -math.huge then rawSpeed else 0', s)
        self.assertIn('* speed / ref)', s)
