"""Guard: the 20-round whole-map audit rule, its loop doc and its board log format.

Master's permanent rule is in `docs/STANDING-RULES.md`, the format and queue item type are in
`docs/MAP-AUDIT-LOOP.md`, and any `map audit round N of 20` heading already on `BOARD-BUFFY.md`
must have all four required parts.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / "docs" / "STANDING-RULES.md"
LOOP = ROOT / "docs" / "MAP-AUDIT-LOOP.md"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BOARD = ROOT / "BOARD-BUFFY.md"

RULE = ("Every time you complete an update, feature, modification or development milestone, you "
        "MUST automatically start a 20-round criticism, audit and repair cycle on the ENTIRE map "
        "— do not wait to be asked.")
ROUND = re.compile(
    r"^### \[(\d{4}-\d{2}-\d{2} \d{2}:\d{2})\] FROM: (\S+)\n\n"
    r"\*\*([^\n]*map audit round (\d+) of 20[^\n]*)\*\*\n\n(.*?)(?=^### \[|\Z)",
    re.S | re.M | re.I)
LABELS = ("Roasted", "Fixed", "Verified", "New problems")

SAMPLE = """### [2026-12-15 22:30] FROM: BUFFY

**claim holds; map audit round 1 of 20: town, light and the route walk**

**Roasted:** whole-map pass over town, rocks, lights and routes.
**Fixed:** one real fix in a file.
**Verified:** one test and one Play read.
**New problems:** none found.

### [2026-12-15 22:00] FROM: BUFFY

**claim holds; another board entry**

Older body.
"""


def rounds(source: str) -> list[dict]:
    found = []
    for match in ROUND.finditer(source):
        found.append({
            "stamp": match.group(1),
            "who": match.group(2),
            "topic": match.group(3),
            "n": int(match.group(4)),
            "body": match.group(5),
        })
    return found


def round_faults(source: str) -> list[str]:
    found: list[str] = []
    for entry in rounds(source):
        number = entry["n"]
        if not 1 <= number <= 20:
            found.append("map audit round %d is outside 1 to 20" % number)
        if "claim" not in entry["topic"].lower():
            found.append("map audit round %d does not name the claim in its first line" % number)
        for label in LABELS:
            part = re.search(r"^\*\*%s:\*\*[ \t]*(.*)$" % re.escape(label), entry["body"], re.M)
            if part is None:
                found.append("map audit round %d is missing **%s:**" % (number, label))
            elif not part.group(1).strip():
                found.append("map audit round %d has an empty **%s:**" % (number, label))
    return found


class MapAuditLoop(unittest.TestCase):
    def test_the_rule_text_is_in_standing_rules(self) -> None:
        source = RULES.read_text(encoding="utf-8")
        self.assertIn(RULE, source)
        self.assertIn("| map-audit-loop |", source)

    def test_the_loop_doc_defines_the_pass_and_the_log(self) -> None:
        self.assertTrue(LOOP.is_file(), "docs/MAP-AUDIT-LOOP.md is missing")
        source = LOOP.read_text(encoding="utf-8")
        for phrase in ("20-round", "ENTIRE map", "critical bugs", "gameplay/navigation",
                       "visual quality", "performance", "polish", "whole map", "round N of 20",
                       "Roasted", "Fixed", "Verified", "New problems", "final assessment",
                       "MAP-AUDIT-20", "BOARD-BUFFY.md", "BOARD-BOOFY.md",
                       "never overwrite Boofy's read-only files", "no fake progress",
                       "no skipped rounds"):
            self.assertIn(phrase, source, "docs/MAP-AUDIT-LOOP.md is missing %r" % phrase)

    def test_a_valid_round_log_passes(self) -> None:
        self.assertEqual([], round_faults(SAMPLE))

    def test_a_round_missing_a_part_fails(self) -> None:
        broken = SAMPLE.replace("**Verified:** one test and one Play read.\n", "")
        found = round_faults(broken)
        self.assertEqual(1, len(found), found)
        self.assertIn("missing **Verified:**", found[0])

    def test_an_empty_part_fails(self) -> None:
        broken = SAMPLE.replace("**Fixed:** one real fix in a file.", "**Fixed:**")
        found = round_faults(broken)
        self.assertEqual(1, len(found), found)
        self.assertIn("empty **Fixed:**", found[0])

    def test_a_round_outside_1_to_20_fails(self) -> None:
        broken = SAMPLE.replace("round 1 of 20", "round 21 of 20")
        found = round_faults(broken)
        self.assertTrue(any("outside 1 to 20" in line for line in found), found)

    def test_a_round_must_name_the_claim(self) -> None:
        broken = SAMPLE.replace("claim holds; map audit round 1 of 20", "map audit round 1 of 20")
        found = round_faults(broken)
        self.assertTrue(any("does not name the claim" in line for line in found), found)

    def test_the_real_board_rounds_follow_the_format(self) -> None:
        found = round_faults(BOARD.read_text(encoding="utf-8"))
        self.assertEqual([], found, "\n" + "\n".join(found))

    def test_the_queue_has_the_initial_map_audit_item_after_p90(self) -> None:
        source = QUEUE.read_text(encoding="utf-8")
        match = re.search(r"^## NEXT$(.*?)^## ", source, re.S | re.M)
        self.assertIsNotNone(match, "QUEUE-REPO has no NEXT section")
        section = match.group(1)
        self.assertIn("MAP-AUDIT-20", section)
        self.assertIn("p90 card capture reference", section)
        self.assertLess(section.index("p90 card capture reference"), section.index("MAP-AUDIT-20"))


if __name__ == "__main__":
    unittest.main()
