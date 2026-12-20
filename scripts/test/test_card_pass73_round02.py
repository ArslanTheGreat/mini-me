"""One subprocess run prints all nine steps in order"""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import *

class T(unittest.TestCase):
    def test_e2e_single_run_output(self) -> None:
        doc_text(self)
        e2e_text(self)
        r = e2e_run()
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = [l for l in r.stdout.splitlines() if l.startswith("STEP ")]
        self.assertEqual(len(lines), 9, r.stdout)
        for i, step in enumerate(STEPS, 1):
            self.assertTrue(lines[i - 1].startswith(f"STEP {i} OK {step}"), lines[i - 1])
        self.assertEqual(len({l.split()[3] for l in lines}), 9)
        self.assertIn("ONE RUN: 9/9 steps OK in order", r.stdout)
        self.assertIn("single run", doc_text(self).lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
