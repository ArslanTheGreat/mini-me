"""Pickaxe feel pass 116 round 12: module audit still reports unused=225 and doc matches (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round12Test(unittest.TestCase):

    def test_round12(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        import subprocess, sys
        cp = subprocess.run([sys.executable, "scripts/test/luau_module_audit.py", "--log", "/tmp/pass116-module-only.log"], cwd=ROOT, text=True, capture_output=True)
        self.assertRegex(cp.stdout + cp.stderr, r"unused=225\b")
        self.assertIn("unused=225", txt(DOC))
        self.assertEqual(len(unused_lines()), 225)

if __name__ == "__main__":
    unittest.main(verbosity=2)
