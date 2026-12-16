"""Guard: proof_ledger.py passes good rows and fails a missing PLAY FRAME.

Uses a temporary ledger with one good row, one PC ONLY row with an absent local path,
and one PLAY FRAME row that names a missing frame.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "scripts" / "proof_ledger.py"
GOOD_FRAME = "captures/p122/hollow-lanterns-w02/01-arrival-gate.jpg"
MISSING_FRAME = "captures/r6-reapply/does-not-exist.jpg"
HEADER = "| area | round | fault and fix | commit | proof |\n| --- | --- | --- | --- | --- |\n"


def run_ledger(body: str) -> subprocess.CompletedProcess[str]:
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as handle:
        handle.write(body)
        ledger = Path(handle.name)
    try:
        return subprocess.run(
            [sys.executable, str(TOOL), "--check", "--ledger", str(ledger)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
    finally:
        ledger.unlink(missing_ok=True)


class ProofLedger(unittest.TestCase):
    def test_one_good_row_passes_and_one_missing_frame_fails(self) -> None:
        good = (
            HEADER
            + f"| test | 1 | fixture | deadbeef | PLAY FRAME {GOOD_FRAME} |\n"
            + "| test | 2 | fixture | deadbeef | TEST ONLY |\n"
            + f"| test | 3 | fixture | deadbeef | PC ONLY {MISSING_FRAME} |\n"
        )
        result = run_ledger(good)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("PLAY FRAME: 1", result.stdout)
        self.assertIn("PC ONLY: 1", result.stdout)
        self.assertIn("TEST ONLY: 1", result.stdout)

        bad = (
            HEADER
            + f"| test | 1 | fixture | deadbeef | PLAY FRAME {GOOD_FRAME} |\n"
            + f"| test | 2 | fixture | deadbeef | PLAY FRAME {MISSING_FRAME} |\n"
        )
        result = run_ledger(bad)
        self.assertNotEqual(0, result.returncode, "a PLAY FRAME row naming a missing file must fail")
        self.assertIn(MISSING_FRAME, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
