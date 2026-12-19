"""Map pass 21 round 1: Lost Meridian return pad boot trusts a blocking DisplayName wait and raw .Value."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GATE = ROOT / "projects/hidden-gems/Server/Top/HG_ReturnToTown.luau"
class MapPass21Round1(unittest.TestCase):
    def test_bounded_waits_and_display_fallback(self) -> None:
        s = GATE.read_text(encoding="utf-8")
        self.assertIn("local function waitFor(parent, name, seconds)", s)
        self.assertIn('waitFor(workspace, "HG_Beta_Link", 10)', s)
        self.assertIn('prompt and prompt:IsA("ProximityPrompt")', s)
        self.assertIn('else "Lost Meridian"', s)
        self.assertNotIn(':WaitForChild("DisplayName").Value', s)
