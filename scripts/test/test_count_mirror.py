"""Guard: the mirrored test count is the number the suite really holds.

The count in `README.md` and in the progress feed is a mirror. It drifted to 781 while the suite
ran 843, because nothing compared the two after a new test landed. This test discovers
`scripts/test` - the same folder the suite runs - and fails when either mirror says another
number. It does not run the tests; discovery counts them, which is the number `unittest` prints
as `Ran N`, so the count is generated from the real suite and cannot drift again.
"""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TESTS = ROOT / "scripts" / "test"
README = ROOT / "README.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"

README_RE = re.compile(r"^#\s*(\d+)\s+tests,\s*stdlib only", re.M)
FEED_RE = re.compile(r"\b(\d+)\s+Python tests\b")


def real_count() -> int:
    """The number of test cases in scripts/test, as discovery finds them."""
    suite = unittest.defaultTestLoader.discover(str(TESTS), top_level_dir=str(TESTS))
    return suite.countTestCases()


def readme_count() -> int:
    found = README_RE.search(README.read_text(encoding="utf-8"))
    if not found:
        raise AssertionError("README has no '# <number> tests, stdlib only' line to mirror")
    return int(found.group(1))


def feed_count() -> int:
    """The first '<number> Python tests' check line, the same one maintain.py reads."""
    raw = json.loads(FEED.read_text(encoding="utf-8"))
    checks = raw.get("checks") if isinstance(raw, dict) else None
    if not isinstance(checks, list):
        raise AssertionError("%s has no checks list" % FEED.relative_to(ROOT))
    found = FEED_RE.findall("\n".join(str(line) for line in checks))
    if not found:
        raise AssertionError("%s has no '<number> Python tests' check line" % FEED.relative_to(ROOT))
    return int(found[0])


class CountMirror(unittest.TestCase):
    def test_readme_mirrors_the_real_suite(self) -> None:
        real, mirrored = real_count(), readme_count()
        self.assertEqual(
            real,
            mirrored,
            "README.md says %d tests, the suite holds %d - run scripts/maintain.py --write" % (mirrored, real),
        )

    def test_feed_mirrors_the_real_suite(self) -> None:
        real, mirrored = real_count(), feed_count()
        self.assertEqual(
            real,
            mirrored,
            "the progress feed says %d Python tests, the suite holds %d - run scripts/maintain.py --write"
            % (mirrored, real),
        )


if __name__ == "__main__":
    unittest.main()
