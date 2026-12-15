"""Guard: every explicit capture file named in docs/PICKAXE-SWING-BLOCKER.md exists.

The page used to cite p155 pose pictures and a p159 picture that were never pushed. This test
finds explicit capture paths with a file extension in that page and fails when one is missing.
"""
from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "docs" / "PICKAXE-SWING-BLOCKER.md"
CAPTURE_PATH = re.compile(
    r"`?(captures/p\d+/[A-Za-z0-9_./*-]+\.(?:jpg|jpeg|png|webp|gif|md|txt|mp4|json))`?")


def capture_paths(source: str) -> list[str]:
    return sorted(set(CAPTURE_PATH.findall(source)))


def missing_captures(source: str, root: Path = ROOT) -> list[str]:
    return ["%s is named in %s but is not in the repo" % (path, PAGE.name)
            for path in capture_paths(source) if not (root / path).is_file()]


class PickaxeBlockerCaptures(unittest.TestCase):
    def test_the_real_page_has_no_missing_capture_paths(self) -> None:
        found = missing_captures(PAGE.read_text(encoding="utf-8"))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_the_page_states_the_pictures_are_not_in_the_repo(self) -> None:
        text = PAGE.read_text(encoding="utf-8")
        self.assertIn("not in this repo", text)
        self.assertIn("captures/p159` is absent", text)

    def test_a_missing_capture_path_fails(self) -> None:
        markdown = ("`captures/p155/GRIP-SWING-PLAN.md` and `captures/p155/swing-strip.png`\n"
                    "and `captures/p159/rc3-frame*.jpg`\n")
        with tempfile.TemporaryDirectory() as hold:
            root = Path(hold)
            folder = root / "captures" / "p155"
            folder.mkdir(parents=True)
            (folder / "GRIP-SWING-PLAN.md").write_text("ok\n", encoding="utf-8")
            found = missing_captures(markdown, root)
        self.assertEqual(2, len(found), found)
        self.assertTrue(any("swing-strip.png" in line for line in found))
        self.assertTrue(any("rc3-frame*.jpg" in line for line in found))


if __name__ == "__main__":
    unittest.main()
