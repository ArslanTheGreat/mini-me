"""Map pass 22 round 2: a reused door model with no TravelPrompt leaves a dead door on the map."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / 'projects/hidden-gems/Server/Top/HG_TravelDoors.luau'
class MapPass22Round2(unittest.TestCase):
    def test_existing_door_gets_prompt(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn('FindFirstChild("TravelPrompt", true)', s)
        self.assertIn('if not (prompt and prompt:IsA("ProximityPrompt")) then', s)
        self.assertIn('local host = existing:FindFirstChild("Handle", true)', s)
        self.assertIn('freshPrompt.Parent = host', s)
