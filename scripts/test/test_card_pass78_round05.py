"""Pass 78 round 5: ids apply script exists, dry-runs by default and has explicit apply flag."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass78_pin import *

class T(unittest.TestCase):
    def test_apply_interface(self) -> None:
        text = apply_text(self)
        self.assertIn("--apply", text)
        self.assertIn("dry run", text.lower())
        result = run_apply(["--help"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for token in ("--apply", "sheet"):
            self.assertIn(token, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main(verbosity=2)
