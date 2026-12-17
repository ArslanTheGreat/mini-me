"""The one-command baseline: verify, show, restore. All on temp copies; the repo is never touched."""

from __future__ import annotations

import contextlib
import io
import pathlib
import shutil
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import baseline  # noqa: E402


class Baseline(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.src = self.tmp / "src"
        self.snap = self.tmp / "snapshot"
        for name in baseline.EXPECTED:
            (self.src / name).parent.mkdir(parents=True, exist_ok=True)
            (self.src / name).write_text("-- old %s\nlocal x = 1\n" % name, encoding="utf-8")
            (self.snap / name).parent.mkdir(parents=True, exist_ok=True)
            (self.snap / name).write_text("-- v794 %s\nlocal x = 2\n" % name, encoding="utf-8")
        self.note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")

    def test_restore_replaces_all_six_files(self) -> None:
        replaced, refused = baseline.restore(self.snap, self.src)
        self.assertEqual([], refused)
        self.assertEqual(6, len(replaced))
        for name in baseline.EXPECTED:
            self.assertIn("v794", (self.src / name).read_text(encoding="utf-8"), name)

    def test_a_missing_snapshot_exits_1_and_changes_nothing(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = baseline.main(["restore", "--to", str(self.tmp / "nope")])
        self.assertEqual(1, code)
        self.assertIn("missing", out.getvalue())
        self.assertIn("old", (self.src / "client/MovePoseRunner.luau").read_text(encoding="utf-8"))

    def test_a_short_snapshot_exits_1_and_changes_nothing(self) -> None:
        (self.snap / "client/FootDust.luau").unlink()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = baseline.main(["restore", "--to", str(self.snap)])
        self.assertEqual(1, code)
        self.assertIn("5 of 6", out.getvalue())
        self.assertIn("client/FootDust.luau", out.getvalue())
        self.assertIn("old", (self.src / "client/MovePoseRunner.luau").read_text(encoding="utf-8"))

    def test_verify_passes_on_a_matching_tree_and_names_the_changed_file(self) -> None:
        files = baseline.sources(ROOT / "projects" / "hidden-gems-beta" / "src")
        self.assertEqual([], baseline.faults(files, self.note))
        files["shared/LocomotionSet.luau"] = files["shared/LocomotionSet.luau"].replace(
            "walk = 136400383016824,", "walk = 136400383016825,")
        found = baseline.faults(files, self.note)
        self.assertEqual(1, len(found), found)
        self.assertIn("shared/LocomotionSet.luau", found[0])
        self.assertIn("walk clip id", found[0])

    def test_verify_on_the_real_repo_prints_baseline_ok(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = baseline.main(["verify"])
        self.assertEqual(0, code)
        self.assertIn("BASELINE OK", out.getvalue())

    def test_show_prints_version_commits_and_the_pinned_table(self) -> None:
        text = baseline.show_text(self.note)
        for needle in ("v794", "d76e238", "4f8732d", "turn", "walkReverse", "walk clip id"):
            self.assertIn(needle, text, needle)


if __name__ == "__main__":
    unittest.main()
