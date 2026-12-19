"""Map pass 23 round 1: a reused map pad with a non-ProximityPrompt WarpPrompt errors bindPads and later pads never wire."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / 'projects/hidden-gems/Server/Top/HG_TravelDoors.luau'
class MapPass23Round1(unittest.TestCase):
    def test_warp_prompt_class_guard(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn('local prompt = pad:FindFirstChild("WarpPrompt")', s)
        self.assertIn('if prompt and not prompt:IsA("ProximityPrompt") then', s)
        self.assertIn('prompt = nil', s)
        self.assertNotIn('local prompt=pad:FindFirstChild("WarpPrompt") or Instance.new("ProximityPrompt")', s)
