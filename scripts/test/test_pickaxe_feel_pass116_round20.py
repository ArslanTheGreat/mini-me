"""Pickaxe feel pass 116 round 20: checks clean and count mirror matches expected tests (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round20Test(unittest.TestCase):

    def test_round20(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        import subprocess, sys
        for cmd in (["scripts/proof_ledger.py", "--check"], ["scripts/queue_check.py"]):
            cp = subprocess.run([sys.executable] + cmd, cwd=ROOT, text=True, capture_output=True)
            self.assertEqual(cp.returncode, 0, cp.stdout + cp.stderr)
        self.assertIn(f"# {EXPECTED_TESTS} tests, stdlib only", txt(README))
        self.assertEqual(EXPECTED_TESTS, 11400)

if __name__ == "__main__":
    unittest.main(verbosity=2)
