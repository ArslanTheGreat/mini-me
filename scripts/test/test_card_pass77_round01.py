"""Pass 77 round 1: installer exists, dry-runs by default, and takes explicit apply and force flags."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass77_pin import *

class T(unittest.TestCase):
    def test_installer_interface(self) -> None:
        text = install_text(self)
        self.assertIn("--apply", text)
        self.assertIn("--force", text)
        self.assertIn("dry run", text.lower())
        result = run_install(["--help"])
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for token in ("--apply", "--force", "folder"):
            self.assertIn(token, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main(verbosity=2)
