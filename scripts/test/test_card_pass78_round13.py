"""Pass 78 round 13: coverage checker lists haves and have-nots and states the drawn fallback is safe."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_coverage_output(self) -> None:
        cover_text(self)
        result = run_cover([])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        out = result.stdout
        missing = missing_girls()
        self.assertGreaterEqual(out.count("HAS ID "), 22, out[:1000])
        self.assertGreaterEqual(out.count("NO ID "), 21, out[:1000])
        for girl in missing:
            self.assertIn(f"NO ID {girl}", out)
        for girl in have_girls():
            self.assertIn(f"HAS ID {girl}", out)
        self.assertIn("CARD ART IDS CHECK: OK - 22/43 ids present, 21 draw the fallback", out)
        self.assertIn("no error", out.lower())
        self.assertIn("drawn", out.lower())

if __name__ == "__main__":
    unittest.main(verbosity=2)
