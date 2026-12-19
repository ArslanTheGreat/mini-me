"""Pass 57 round 17: a missing find plinth counts as disagreeing in the FindTruth report."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass57_pin import ROOT, read
TRUTH = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FindTruth.luau"
MAP_TRUTH = ROOT / "projects" / "hidden-gems" / "Server" / "FindTruth.luau"

class T(unittest.TestCase):
    def test_missing_part_counts_wrong(self) -> None:
        src = read(TRUTH)
        self.assertEqual(TRUTH.read_text(encoding="utf-8"), MAP_TRUTH.read_text(encoding="utf-8"))
        report = src[src.index("local function report(label, mod)"):src.index("function Truth.start()")]
        self.assertIn('if not part then\n\t\t\twhich = "part missing"\n\t\t\twrong += 1\n', report)
        self.assertIn('elseif d > 4 then\n\t\t\twhich = "part is wrong"\n\t\t\twrong += 1', report)

if __name__ == "__main__":
    unittest.main(verbosity=2)
