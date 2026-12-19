"""Pass 57 round 18: FindTruth validates its module once at start instead of an unreachable report guard."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import ROOT, read
TRUTH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindTruth.luau"
MAP_TRUTH = ROOT / "projects" / "hidden-gems" / "Server" / "FindTruth.luau"

class T(unittest.TestCase):
    def test_report_guard_moved_to_start(self) -> None:
        src = read(TRUTH)
        self.assertEqual(TRUTH.read_text(encoding="utf-8"), MAP_TRUTH.read_text(encoding="utf-8"))
        report = src[src.index("local function report(label, mod)"):src.index("function Truth.start()")]
        self.assertNotIn('type(label) ~= "string" or type(mod) ~= "table" or type(mod.finds) ~= "function"', report)
        start = src[src.index("function Truth.start()"):]
        self.assertIn('if type(mod) ~= "table" or type(mod.finds) ~= "function" then', start)
        self.assertLess(start.index('if type(mod) ~= "table"'), start.index("started = true"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
