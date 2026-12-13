"""Guard: a save lock past its expiry is said out loud, not left to block a side.

`scripts/lock_check.py` reads `SAVE-LOCK.md` and prints FREE, HELD or STALE. These tests run it on
real lock files in a temp folder, so a passing check is proved to be able to fail.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "scripts" / "lock_check.py"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)


class LockCheck(unittest.TestCase):
    def setUp(self) -> None:
        self.hold = tempfile.TemporaryDirectory()
        self.dir = Path(self.hold.name)
        self.addCleanup(self.hold.cleanup)

    def lock(self, holder: str = "PARTNER", since: int = -5, expires: int = 15) -> str:
        now = datetime.now()
        path = self.dir / "SAVE-LOCK.md"
        path.write_text("HOLDER: %s\nSINCE: %s local\nEXPIRES: %s local\nNOTE: test\n" % (
            holder,
            (now + timedelta(minutes=since)).strftime("%Y-%m-%d %H:%M"),
            (now + timedelta(minutes=expires)).strftime("%Y-%m-%d %H:%M")), encoding="utf-8")
        return str(path)

    def test_a_free_lock_passes(self) -> None:
        done = run("--lock", self.lock(holder="nobody", since=-40, expires=-20))
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("LOCK FREE", done.stdout)

    def test_a_released_lock_with_no_times_passes(self) -> None:
        # the build side releases the lock with a dash for each time, which is the normal end state
        path = self.dir / "SAVE-LOCK.md"
        path.write_text("HOLDER: nobody\nSINCE: \u2014\nEXPIRES: \u2014\nNOTE: released\n",
                        encoding="utf-8")
        done = run("--lock", str(path))
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("LOCK FREE", done.stdout)

    def test_a_held_lock_passes_and_says_until_when(self) -> None:
        done = run("--lock", self.lock())
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("LOCK HELD - held by PARTNER until", done.stdout)

    def test_a_stale_lock_fails_with_a_non_zero_exit(self) -> None:
        done = run("--lock", self.lock(since=-30, expires=-1))
        self.assertEqual(1, done.returncode, "a lock past EXPIRES must fail the check")
        self.assertIn("LOCK STALE", done.stdout)
        self.assertIn("say on your board", done.stdout)

    def test_a_lock_with_no_expiry_is_refused(self) -> None:
        path = self.dir / "SAVE-LOCK.md"
        path.write_text("HOLDER: PARTNER\n", encoding="utf-8")
        done = run("--lock", str(path))
        self.assertEqual(2, done.returncode)
        self.assertIn("has no SINCE or EXPIRES", done.stderr)

    def test_a_missing_lock_is_refused(self) -> None:
        done = run("--lock", str(self.dir / "nowhere.md"))
        self.assertEqual(2, done.returncode)
        self.assertIn("cannot read", done.stderr)


if __name__ == "__main__":
    unittest.main()
