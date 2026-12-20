"""Pickaxe feel pass 116 round 11: luau_audits.py prints UNUSED WARNING with count and keeps exit code (TEST ONLY)."""
from __future__ import annotations
import re, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from pass116_pin import *

class PickaxeFeelPass116Round11Test(unittest.TestCase):

    def test_round11(self):
        self.assertTrue(DOC.is_file(), "docs/UNUSED-MODULES.md missing")
        w = txt(WRAPPER)
        self.assertIn("UNUSED WARNING", w)
        self.assertIn("not a failure", w)
        self.assertIn("ok = parse_code == 0 and module_code == 0", w)
        import subprocess, sys
        cp = subprocess.run([sys.executable, "scripts/luau_audits.py", "--log", "/tmp/pass116-luau-audits.log", "--parse-log", "/tmp/pass116-parse.log", "--module-log", "/tmp/pass116-module.log"], cwd=ROOT, text=True, capture_output=True)
        out = cp.stdout + cp.stderr
        self.assertRegex(out, r"UNUSED WARNING: 225 modules nothing requires")
        self.assertEqual(cp.returncode, 1, "known faults still exit 1; warning adds no failure")
        self.assertEqual(out.strip().splitlines()[-1], "LUAU AUDITS FAIL")

if __name__ == "__main__":
    unittest.main(verbosity=2)
