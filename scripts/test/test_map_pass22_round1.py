"""Map pass 22 round 1: map door travel blocks when the map place has no Save module or hangs on an unbounded wait."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / 'projects/hidden-gems/Server/Top/HG_TravelDoors.luau'
class MapPass22Round1(unittest.TestCase):
    def test_save_module_optional_and_bounded(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertNotIn('WaitForChild("Save")', s)
        self.assertIn('WaitForChild("Save", 5)', s)
        self.assertIn('if Save then', s)
        self.assertIn('return Save.save(player)', s)
