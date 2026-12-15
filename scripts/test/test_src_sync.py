"""Tests for scripts/src_sync.py: apply a unified diff under src only, safely.

Every test works in a temporary tree. Nothing here touches the real src.
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "src_sync.py"
SRC = "projects/hidden-gems-beta/src"


class SrcSyncTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / SRC).mkdir(parents=True)

    def write_src(self, relative: str, text: str) -> Path:
        path = self.root / SRC / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def run_sync(self, patch_text: str, check: bool = False) -> subprocess.CompletedProcess:
        patch = self.root / "change.patch"
        patch.write_text(patch_text, encoding="utf-8")
        command = [sys.executable, str(SCRIPT), "apply", "--patch", str(patch)]
        if check:
            command.append("--check")
        return subprocess.run(command, cwd=self.root, capture_output=True, text=True)

    def test_a_clean_patch_applies_and_deletes_its_backup(self) -> None:
        file = self.write_src("shared/Alpha.luau", "local a = 1\nlocal b = 2\nreturn a + b\n")
        patch = (
            "--- a/projects/hidden-gems-beta/src/shared/Alpha.luau\n"
            "+++ b/projects/hidden-gems-beta/src/shared/Alpha.luau\n"
            "@@ -1,3 +1,3 @@\n"
            " local a = 1\n"
            "-local b = 2\n"
            "+local b = 20\n"
            " return a + b\n"
        )
        result = self.run_sync(patch)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(
            "local a = 1\nlocal b = 20\nreturn a + b\n",
            file.read_text(encoding="utf-8"),
        )
        self.assertIn("projects/hidden-gems-beta/src/shared/Alpha.luau", result.stdout)
        self.assertIn("+1 -1", result.stdout)
        self.assertEqual([], list(file.parent.glob("*.bak")))

    def test_a_patch_with_one_bad_hunk_leaves_every_file_byte_identical(self) -> None:
        alpha = self.write_src("shared/Alpha.luau", "local a = 1\nlocal b = 2\n")
        beta = self.write_src("shared/Beta.luau", "local c = 3\nlocal d = 4\n")
        alpha_before = alpha.read_bytes()
        beta_before = beta.read_bytes()
        patch = (
            "--- a/projects/hidden-gems-beta/src/shared/Alpha.luau\n"
            "+++ b/projects/hidden-gems-beta/src/shared/Alpha.luau\n"
            "@@ -1,2 +1,2 @@\n"
            " local a = 1\n"
            "-local b = 2\n"
            "+local b = 20\n"
            "--- a/projects/hidden-gems-beta/src/shared/Beta.luau\n"
            "+++ b/projects/hidden-gems-beta/src/shared/Beta.luau\n"
            "@@ -1,2 +1,2 @@\n"
            " local c = 3\n"
            "-this line is not in Beta\n"
            "+local d = 40\n"
        )
        result = self.run_sync(patch)
        self.assertEqual(1, result.returncode)
        self.assertIn("Beta.luau", result.stderr)
        self.assertEqual(alpha_before, alpha.read_bytes())
        self.assertEqual(beta_before, beta.read_bytes())
        self.assertEqual([], list((self.root / SRC).rglob("*.bak")))

    def test_a_path_outside_src_is_refused_and_changes_nothing(self) -> None:
        outside = self.root / "README.md"
        outside.write_text("read me\n", encoding="utf-8")
        inside = self.write_src("shared/Alpha.luau", "local a = 1\n")
        before = inside.read_bytes()
        patch = (
            "--- a/README.md\n"
            "+++ b/README.md\n"
            "@@ -1 +1 @@\n"
            "-read me\n"
            "+changed\n"
        )
        result = self.run_sync(patch)
        self.assertEqual(1, result.returncode)
        self.assertIn("README.md", result.stderr)
        self.assertIn("outside", result.stderr)
        self.assertEqual("read me\n", outside.read_text(encoding="utf-8"))
        self.assertEqual(before, inside.read_bytes())
        self.assertEqual([], list(self.root.rglob("*.bak")))

    def test_check_prints_what_would_change_and_writes_nothing(self) -> None:
        file = self.write_src("shared/Alpha.luau", "local a = 1\nlocal b = 2\n")
        before = file.read_bytes()
        before_entries = sorted(str(path.relative_to(self.root)) for path in self.root.rglob("*"))
        patch = (
            "--- a/projects/hidden-gems-beta/src/shared/Alpha.luau\n"
            "+++ b/projects/hidden-gems-beta/src/shared/Alpha.luau\n"
            "@@ -1,2 +1,2 @@\n"
            " local a = 1\n"
            "-local b = 2\n"
            "+local b = 20\n"
        )
        result = self.run_sync(patch, check=True)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertIn("would change", result.stdout)
        self.assertIn("projects/hidden-gems-beta/src/shared/Alpha.luau", result.stdout)
        self.assertIn("+1 -1", result.stdout)
        self.assertEqual(before, file.read_bytes())
        after_entries = sorted(str(path.relative_to(self.root)) for path in self.root.rglob("*"))
        self.assertEqual(["change.patch", *before_entries], after_entries)


if __name__ == "__main__":
    unittest.main()
