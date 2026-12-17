"""World pass 6 round 20: travel door prompts must be enabled only for a real other-place destination."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"
TOP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_TravelDoors.luau"
class T(unittest.TestCase):
    def test_prompt_enabled_guard(self):
        for p in (B, M, TOP):
            s = p.read_text(encoding="utf-8")
            self.assertIn("local hasDestination = Places[door.key] ~= nil and Places[door.key] ~= game.PlaceId", s, str(p))
            self.assertIn("prompt.Enabled = false", s, str(p))
            self.assertIn("if hasDestination then", s, str(p))
            self.assertIn("prompt.Enabled = true", s, str(p))
if __name__ == "__main__": unittest.main()
