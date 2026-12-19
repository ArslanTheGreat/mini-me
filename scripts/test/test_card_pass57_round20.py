"""Pass 57 round 20: FindGround removes the unreachable non-table ignore branch."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import ROOT, read
GROUND = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindGround.luau"
MAP_GROUND = ROOT / "projects" / "hidden-gems" / "Server" / "FindGround.luau"

class T(unittest.TestCase):
    def test_dead_ignore_branch_removed(self) -> None:
        src = read(GROUND)
        self.assertEqual(GROUND.read_text(encoding="utf-8"), MAP_GROUND.read_text(encoding="utf-8"))
        helper = src[src.index("local function solidGroundAt"):src.index("function Ground.start()")]
        self.assertNotIn('if type(ignore) ~= "table" then', helper)
        self.assertIn("overlapParams.FilterDescendantsInstances = ignore", helper)
        self.assertEqual(helper.count("overlapParams.FilterDescendantsInstances = ignore"), 1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
