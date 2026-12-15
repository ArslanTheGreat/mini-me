"""Guard: every explicit capture file named in docs/CARD-UI-RULES.md exists in the repo.

The page cited captures/p90/07-cards.jpg, which was never pushed. This test finds explicit
capture paths with a file extension in CARD-UI-RULES.md and fails when one is missing.
"""
from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "docs" / "CARD-UI-RULES.md"
CAPTURE_PATH = re.compile(
    r"`?(captures/p\d+/[A-Za-z0-9_./*-]+\.(?:jpg|jpeg|png|webp|gif|md|txt|mp4|json))`?")


def capture_paths(source: str) -> list[str]:
    return sorted(set(CAPTURE_PATH.findall(source)))


def missing_captures(source: str, root: Path = ROOT) -> list[str]:
    return ["%s is named in %s but is not in the repo" % (path, PAGE.name)
            for path in capture_paths(source) if not (root / path).is_file()]


class CardUiRulesCaptures(unittest.TestCase):
    def test_the_real_page_has_no_missing_capture_paths(self) -> None:
        found = missing_captures(PAGE.read_text(encoding="utf-8"))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_the_page_says_the_p90_still_is_missing(self) -> None:
        text = PAGE.read_text(encoding="utf-8")
        self.assertIn("not in this repo", text)
        self.assertIn("07-cards.jpg", text)
        self.assertNotIn("captures/p90", text)

    def test_a_missing_capture_path_fails(self) -> None:
        markdown = "See `captures/p90/07-cards.jpg` for the card still.\n"
        with tempfile.TemporaryDirectory() as hold:
            root = Path(hold)
            found = missing_captures(markdown, root)
            self.assertEqual(1, len(found), found)
            self.assertIn("captures/p90/07-cards.jpg", found[0])
            self.assertIn("not in the repo", found[0])
            folder = root / "captures" / "p90"
            folder.mkdir(parents=True)
            (folder / "07-cards.jpg").write_bytes(b"jpg")
            self.assertEqual([], missing_captures(markdown, root))


if __name__ == "__main__":
    unittest.main()
