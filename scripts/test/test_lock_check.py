"""Guard: a save lock past its expiry is said out loud, and it cannot be taken twice.

`scripts/lock_check.py` reads `SAVE-LOCK.md` and prints FREE, HELD or STALE; `take` writes one name
with an expiry 20 minutes ahead. These tests run it on real lock files in a temp folder, so a
passing check is proved to be able to fail.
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

    # Taking the lock: one name at a time, and no double take.

    def take(self, path: str, holder: str = "BUFFY") -> subprocess.CompletedProcess:
        return run("take", "--holder", holder, "--lock", path)

    def test_a_take_writes_your_name_and_an_expiry(self) -> None:
        path = self.lock(holder="nobody", since=-40, expires=-30)
        done = self.take(path)
        self.assertEqual(0, done.returncode, done.stderr)
        self.assertIn("LOCK TAKEN - held by BUFFY until", done.stdout)
        text = Path(path).read_text(encoding="utf-8")
        self.assertIn("HOLDER: BUFFY", text)
        self.assertIn("NOTE: test", text, "a take keeps every line it does not own")
        checked = run("--lock", path)
        self.assertIn("LOCK HELD - held by BUFFY", checked.stdout)

    def test_a_take_is_refused_while_another_name_holds_it(self) -> None:
        path = self.lock(holder="PARTNER", since=-2, expires=18)
        before = Path(path).read_text(encoding="utf-8")
        done = self.take(path, holder="BUFFY")
        self.assertEqual(1, done.returncode, "a held lock must refuse a second holder")
        self.assertIn("LOCK REFUSED - another name holds it", done.stdout)
        self.assertIn("PARTNER", done.stdout)
        self.assertEqual(before, Path(path).read_text(encoding="utf-8"),
                         "a refused take must not touch the lock")

    def test_a_second_take_by_the_same_name_is_refused(self) -> None:
        path = self.lock(holder="BUFFY", since=-2, expires=18)
        done = self.take(path, holder="BUFFY")
        self.assertEqual(1, done.returncode, "the lock cannot be taken twice")
        self.assertIn("LOCK REFUSED - BUFFY already holds it", done.stdout)

    def test_a_take_over_a_stale_lock_succeeds_and_says_so(self) -> None:
        path = self.lock(holder="PARTNER", since=-30, expires=-1)
        done = self.take(path, holder="BUFFY")
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("LOCK TAKEN - held by BUFFY", done.stdout)
        self.assertIn("took over the stale lock from PARTNER", done.stdout)
        self.assertIn("HOLDER: BUFFY", Path(path).read_text(encoding="utf-8"))

    def test_a_take_with_no_holder_is_refused(self) -> None:
        path = self.lock(holder="nobody", since=-40, expires=-30)
        done = run("take", "--lock", path)
        self.assertEqual(2, done.returncode)
        self.assertIn("take needs --holder", done.stderr)

    def test_a_take_by_nobody_is_refused(self) -> None:
        path = self.lock(holder="nobody", since=-40, expires=-30)
        done = self.take(path, holder="nobody")
        self.assertEqual(2, done.returncode, "a released lock is not a holder")
        self.assertIn("needs a real holder name", done.stderr)


if __name__ == "__main__":
    unittest.main()
