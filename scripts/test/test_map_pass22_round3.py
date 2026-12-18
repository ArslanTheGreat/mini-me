"""Map pass 22 round 3: bindPads connects Triggered on a ReturnPrompt without checking it is a ProximityPrompt."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / 'projects/hidden-gems/Server/Top/HG_TravelDoors.luau'
class MapPass22Round3(unittest.TestCase):
    def test_return_prompt_class(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn('if back and not back:IsA("ProximityPrompt") then', s)
        self.assertIn('back = nil', s)
