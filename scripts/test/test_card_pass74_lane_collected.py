"""Collect the card lane orphan test and guard files in the default test run, and check every lane pair."""
from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass73_pin import LANE_PAIRS, E2E as E2E73, ROOT


class T(unittest.TestCase):
    def test_currency_drift_guard_collected(self) -> None:
        import card_pass68_guard as guard
        self.assertEqual(guard.errors(), [])

    def test_e2e_run_collected(self) -> None:
        self.assertTrue(E2E73.is_file(), "scripts/test/card_pass73_e2e.py missing")
        r = subprocess.run([sys.executable, str(E2E73)], cwd=ROOT, text=True, capture_output=True, timeout=120)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("ONE RUN: 9/9 steps OK in order", r.stdout)

    def test_all_lane_pairs_byte_identical(self) -> None:
        self.assertEqual(len(LANE_PAIRS), 8)
        for name, a, b in LANE_PAIRS:
            self.assertTrue(a.is_file() and b.is_file(), f"missing pair file for {name}")
            self.assertEqual(a.read_bytes(), b.read_bytes(), f"{name} differs between BETA and map copy")


if __name__ == "__main__":
    unittest.main(verbosity=2)
