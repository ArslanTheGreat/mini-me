"""Guard: while a claim is open, every board heading names it in its first line.

The owner's words, 12 Dec 2026: the claim is pinned in `plans/BOOFY-CLAIM.md`, and later work may
sit above it on the board **as long as each heading names the claim in its first line**. This test
reads two files, no network: the newest heading on `BOARD-BUFFY.md` and the claim file.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLAIM = ROOT / "plans" / "BOOFY-CLAIM.md"
BOARD = ROOT / "BOARD-BUFFY.md"
HEADING = re.compile(r"^### \[\d{4}-\d{2}-\d{2} \d{2}:\d{2}\] FROM: \S+", re.M)
NAMED = ("claim", "plans/boofy-claim.md")


def topic(source: str) -> str | None:
    """The bold first line of the newest heading, or None when the board has no heading."""
    match = HEADING.search(source)
    if not match:
        return None
    for line in source[match.end():].splitlines():
        line = line.strip().strip("*").strip()
        if line and not line.startswith("###"):
            return line
        if line.startswith("###"):
            return None
    return None


def faults(claim_open: bool, heading: str | None) -> list[str]:
    if not claim_open:
        return []
    if heading is None:
        return ["claim-heading: plans/BOOFY-CLAIM.md is open but BOARD-BUFFY.md has no heading"]
    if any(name in heading.lower() for name in NAMED):
        return []
    return ["claim-heading: the newest heading does not name the claim in its first line: %r"
            % heading[:80]]


class ClaimHeading(unittest.TestCase):
    def test_a_heading_that_names_the_claim_passes(self) -> None:
        self.assertEqual([], faults(True, "claim holds: three above-ground items"))
        self.assertEqual([], faults(True, "the claim is pinned; the hunt moved"))

    def test_a_heading_that_ignores_the_claim_fails(self) -> None:
        found = faults(True, "the cookbook is done")
        self.assertEqual(1, len(found), "a heading that does not name an open claim must fail")
        self.assertIn("does not name the claim", found[0])

    def test_no_claim_means_no_rule(self) -> None:
        self.assertEqual([], faults(False, "anything at all"))

    def test_the_topic_is_the_bold_line_under_the_heading(self) -> None:
        block = ("### [2026-12-12 23:24] FROM: PARTNER\n\n**claim holds: three items**\n\nbody\n"
                 "### [2026-12-12 23:17] FROM: PARTNER\n\n**older**\n")
        self.assertEqual("claim holds: three items", topic(block))

    def test_the_real_board_names_the_claim_while_it_is_open(self) -> None:
        found = faults(CLAIM.exists(), topic(BOARD.read_text(encoding="utf-8")))
        self.assertEqual([], found, "\n" + "\n".join(found))


if __name__ == "__main__":
    unittest.main()
