"""Pass 57 round 19: FindGround's seam recheck ignores its own ledge so both report labels can occur."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import ROOT, read
GROUND = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
MAP_GROUND = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"

class T(unittest.TestCase):
    def test_seam_recheck_ignores_ledge(self) -> None:
        src = read(GROUND)
        self.assertEqual(GROUND.read_text(encoding="utf-8"), MAP_GROUND.read_text(encoding="utf-8"))
        self.assertIn("groundedBelow = solidGroundAt(seam.Position, seam.Position.Y + 1, 7.2, { folder })", src)
        self.assertIn('groundedBelow and "solid ground within reach" or "still nothing"', src)

if __name__ == "__main__":
    unittest.main(verbosity=2)
