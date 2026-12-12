"""Guard: no side can sit with an empty NOW and work waiting in NEXT.

`scripts/queue_check.py` reads the four queue files. These tests run it on the real `plans/`
folder, then on copies with one fault each, so a passing check is proved to be able to fail.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "scripts" / "queue_check.py"
PLANS = ROOT / "plans"
QUEUES = ("QUEUE-BUILD.md", "QUEUE-STUDIO.md", "QUEUE-REPO.md", "QUEUE-BOOFY.md")

GOOD = """# QUEUE-TEST

Rules: `docs/STANDING-RULES.md`.

## DONE

- something.

## NOW

A job is running.

## NEXT

1. First.
2. Second.
"""

EMPTY_NOW = GOOD.replace("A job is running.\n", "")


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True)


class QueueCheck(unittest.TestCase):
    def setUp(self) -> None:
        self.hold = tempfile.TemporaryDirectory()
        self.dir = Path(self.hold.name)
        self.addCleanup(self.hold.cleanup)
        for name in QUEUES:
            shutil.copy(PLANS / name, self.dir / name)

    def write(self, name: str, text: str) -> None:
        (self.dir / name).write_text(text, encoding="utf-8")

    def check(self) -> subprocess.CompletedProcess:
        return run("--plans", str(self.dir))

    def test_the_real_queues_pass(self) -> None:
        done = run()
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("QUEUE OK", done.stdout)

    def test_a_copy_of_the_real_queues_passes(self) -> None:
        done = self.check()
        self.assertEqual(0, done.returncode, done.stdout)
        self.assertIn("QUEUE OK", done.stdout)

    def test_a_missing_queue_file_fails(self) -> None:
        (self.dir / "QUEUE-BOOFY.md").unlink()
        done = self.check()
        self.assertEqual(1, done.returncode)
        self.assertIn("QUEUE-BOOFY.md: missing", done.stdout)

    def test_an_empty_now_with_work_in_next_fails(self) -> None:
        self.write("QUEUE-REPO.md", EMPTY_NOW)
        done = self.check()
        self.assertEqual(1, done.returncode)
        self.assertIn("QUEUE-REPO.md: NOW is empty while NEXT holds 2 items", done.stdout)
        self.assertIn("never-idle", done.stdout)

    def test_an_empty_now_with_an_empty_next_passes(self) -> None:
        self.write("QUEUE-REPO.md", GOOD.replace("1. First.\n2. Second.\n", ""))
        done = self.check()
        self.assertEqual(0, done.returncode, done.stdout)

    def test_a_missing_list_fails(self) -> None:
        self.write("QUEUE-STUDIO.md", GOOD.replace("## NOW", "## RUNNING"))
        done = self.check()
        self.assertEqual(1, done.returncode)
        self.assertIn("QUEUE-STUDIO.md: no ## NOW list", done.stdout)

    def test_a_queue_that_does_not_link_the_rules_fails(self) -> None:
        self.write("QUEUE-BUILD.md", GOOD.replace("`docs/STANDING-RULES.md`", "the rules"))
        done = self.check()
        self.assertEqual(1, done.returncode)
        self.assertIn("does not link docs/STANDING-RULES.md", done.stdout)

    def test_six_items_in_next_fail(self) -> None:
        self.write("QUEUE-BOOFY.md", GOOD.replace("2. Second.\n",
                                                  "2. Second.\n3. Third.\n4. Fourth.\n"
                                                  "5. Fifth.\n6. Sixth.\n"))
        done = self.check()
        self.assertEqual(1, done.returncode)
        self.assertIn("NEXT holds 6 items", done.stdout)


if __name__ == "__main__":
    unittest.main()
