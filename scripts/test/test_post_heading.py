"""Guard: the heading writer stays claim-aware and inserts above the real board heading.

`plans/BOOFY-CLAIM.md` is open, so `scripts/post_heading.py` must refuse a topic that does not
name the claim before it writes anything. It also inserts above the newest heading on the real
`BOARD-BUFFY.md`, whose first line is a heading with no title block.
"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import post_heading  # noqa: E402

BOARD_TEXT = "### [2026-12-15 21:00] FROM: BUFFY\n\n**older**\n\nbody\n"


class PostHeading(unittest.TestCase):
    def test_claim_open_requires_the_topic_to_name_the_claim(self) -> None:
        found = post_heading.check("BUFFY", "the bag is closed", ["line"], claim_open=True)
        self.assertEqual(1, len(found), found)
        self.assertIn("open claim", found[0])
        self.assertEqual([], post_heading.check("BUFFY", "claim holds: the bag is closed",
                                                ["line"], claim_open=True))

    def test_no_open_claim_means_no_rule(self) -> None:
        self.assertEqual([], post_heading.check("BUFFY", "anything at all", ["line"],
                                                claim_open=False))

    def test_first_heading_skips_title_lines(self) -> None:
        lines = ["# BOARD\n", "\n", "how to\n", "### [2026-12-12 00:00] FROM: BUFFY\n"]
        self.assertEqual(3, post_heading.first_heading(lines))
        self.assertIsNone(post_heading.first_heading(["# no headings\n"]))

    def test_main_refuses_to_write_when_claim_is_open_and_topic_ignores_it(self) -> None:
        with tempfile.TemporaryDirectory() as hold:
            board = Path(hold) / "BOARD-BUFFY.md"
            board.write_text(BOARD_TEXT, encoding="utf-8")
            claim = Path(hold) / "BOOFY-CLAIM.md"
            claim.write_text("# claim\n", encoding="utf-8")
            with mock.patch.object(post_heading, "BOARD", board), \
                    mock.patch.object(post_heading, "CLAIM", claim):
                with contextlib.redirect_stderr(io.StringIO()) as err:
                    code = post_heading.main(["--topic", "the bag is closed", "--line", "landed"])
            self.assertEqual(2, code)
            self.assertIn("open claim", err.getvalue())
            self.assertEqual(BOARD_TEXT, board.read_text(encoding="utf-8"),
                             "a refused heading wrote the board")

    def test_main_inserts_above_the_first_heading_on_the_real_board_shape(self) -> None:
        with tempfile.TemporaryDirectory() as hold:
            board = Path(hold) / "BOARD-BUFFY.md"
            board.write_text(BOARD_TEXT, encoding="utf-8")
            claim = Path(hold) / "missing-claim.md"
            with mock.patch.object(post_heading, "BOARD", board), \
                    mock.patch.object(post_heading, "CLAIM", claim):
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    code = post_heading.main(["--topic", "claim holds: newer", "--line", "landed"])
            self.assertEqual(0, code, out.getvalue())
            text = board.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("### ["), text[:40])
            self.assertIn("FROM: BUFFY", text)
            self.assertLess(text.index("claim holds: newer"), text.index("**older**"))
            self.assertIn("1 before, 2 after, 0 older headings lost", out.getvalue())

    def test_real_board_has_a_heading_to_insert_above(self) -> None:
        lines = post_heading.BOARD.read_text(encoding="utf-8").splitlines(keepends=True)
        self.assertIsNotNone(post_heading.first_heading(lines))


if __name__ == "__main__":
    unittest.main()
