"""Guard: a parked item stays in the PARKED section and out of the work lists.

`mine-parked` and `chibis-parked` in `docs/STANDING-RULES.md`: no side starts, claims or plans a mine
item or a chibi until the owner unparkes it. This test reads the four queue files and fails when a
parked word appears in DONE, NOW, NEXT or Later instead of the `PARKED` section.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLANS = ROOT / "plans"
QUEUES = ("QUEUE-BUILD.md", "QUEUE-STUDIO.md", "QUEUE-REPO.md", "QUEUE-BOOFY.md")
PARKED = "PARKED - chibis, then the mine"
WORDS = ("riser", "floating part", "rock skirt", "buried seam", "cave light", "deepcavern",
         "deep cavern", "chibi", "card art", "mine mouth", "mine light")
ALLOWED = ("parked", "waits with the mine", "not parked", "no side", "do not")


def sections(text: str) -> list[tuple[str, str]]:
    """(heading, body) for each `## ` section, with the heading in capitals."""
    found: list[tuple[str, str]] = []
    name = None
    body: list[str] = []
    for line in text.splitlines():
        if line.startswith("## "):
            if name is not None:
                found.append((name, "\n".join(body)))
            name, body = line[3:].strip().upper(), []
            continue
        if name is not None:
            body.append(line)
    if name is not None:
        found.append((name, "\n".join(body)))
    return found


def faults_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    found = []
    for heading, body in sections(text):
        # DONE is a record of what happened, so it may name parked work. So may PARKED itself.
        if heading == "DONE" or heading.startswith(PARKED.upper()):
            continue
        for line in body.splitlines():
            lower = line.lower()
            if any(skip in lower for skip in ALLOWED):
                continue
            for word in WORDS:
                if word in lower:
                    found.append("%s: %s names a parked item (%r) outside PARKED - rule mine-parked"
                                 % (path.name, heading.title(), line.strip()[:70]))
                    break
    return found


def faults() -> list[str]:
    found: list[str] = []
    for name in QUEUES:
        path = PLANS / name
        if path.is_file():
            found.extend(faults_file(path))
    return found


class ParkedItems(unittest.TestCase):
    def test_a_parked_word_in_next_fails(self) -> None:
        found = faults_file(self._write("## DONE\n\n- nothing.\n\n## NOW\n\n- work.\n\n"
                                        "## NEXT\n\n1. The floating parts in the mine.\n"))
        self.assertEqual(1, len(found), found)
        self.assertIn("rule mine-parked", found[0])

    def test_the_same_word_inside_parked_passes(self) -> None:
        found = faults_file(self._write("## NOW\n\n- work.\n\n## %s (owner's word)\n\n"
                                        "- The floating parts in the mine.\n" % PARKED.upper()))
        self.assertEqual([], found)

    def test_a_line_that_says_parked_passes(self) -> None:
        found = faults_file(self._write("## NEXT\n\n1. The riser is parked with the mine.\n"))
        self.assertEqual([], found)

    def test_a_done_record_may_name_parked_work(self) -> None:
        found = faults_file(self._write("## DONE\n\n- Pass 139: the cave light landed.\n\n"
                                        "## NOW\n\n- work.\n"))
        self.assertEqual([], found, "a record is not a plan")

    def test_the_real_queues_pass(self) -> None:
        found = faults()
        self.assertEqual([], found, "\n" + "\n".join(found))

    def _write(self, body: str) -> Path:
        import tempfile
        hold = getattr(self, "hold", None)
        if hold is None:
            hold = self.hold = tempfile.TemporaryDirectory()
            self.addCleanup(hold.cleanup)
        path = Path(hold.name) / "QUEUE-TEST.md"
        path.write_text("# test\n\n" + body, encoding="utf-8")
        return path


if __name__ == "__main__":
    unittest.main()
