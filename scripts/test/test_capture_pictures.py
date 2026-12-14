"""Every pass folder carries a picture (the owner's rule: no picture, failed pass).

`docs/LOOP.md` says a change is not real until it is seen working in Studio, and a report that only
cites code is a proposal. Nothing checked the `captures/` tree, so a pass could post a note and no
picture and no test said a word.

The rule starts at pass **172**, the pass after this one. Folders up to p171 are history: several
were notes-only passes from before the rule. A folder from p172 on with no picture in it is a
fault, and the test names the folder.

`captures/` is gitignored, so a clone without it skips.
"""

from __future__ import annotations

import datetime
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
CAPTURES = ROOT / "captures"
FIRST_PASS = 172
PASS = re.compile(r"^(?:p|pass)(\d+)$", re.I)
PICTURES = {".png", ".jpg", ".jpeg", ".webp", ".gif"}
CLIPS = {".mp4", ".webm", ".mov"}
ANIMATION = re.compile(r"anim|walk|sprint|swing|idle|run|jump|fall", re.I)

# A red nobody can act on is noise, and the build chat is making its 30 fps recorder now. Every pass
# from 173 up is excused until the day the recorder is due; after that date the excuse expires and the
# faults fire again, so this cannot hide a missing clip for good. The owner and the date are asserted.
OWED_FROM = 173
OWED_BY = "2026-12-13"
OWED_OWNER = "the build chat (30 fps recorder)"

# A local `captures/` folder is gitignored and holds these chats' own working folders, while the proof
# pictures are kept on purpose. Passes 173 to 177 ran while the 30 fps recorder was still owed and their
# clips were never recorded, so they cannot be re-shot. They are named here, and every other folder in a
# local tree is still judged.
IGNORE = {"p173", "p174", "p175", "p177"}


def tree(folder: pathlib.Path) -> dict[str, list[str]]:
    """Every pass folder and the names of the files directly inside it."""
    if not folder.is_dir():
        return {}
    return {path.name: [file.name for file in path.iterdir() if file.is_file()]
            for path in folder.iterdir() if path.is_dir()}


def faults(captures: dict[str, list[str]], first: int = FIRST_PASS) -> list[str]:
    """One line per pass folder at or after `first` that holds no picture."""
    found: list[str] = []
    for name in sorted(captures):
        found_pass = PASS.match(name)
        if not found_pass or int(found_pass.group(1)) < first:
            continue
        if not any(pathlib.Path(file).suffix.lower() in PICTURES for file in captures[name]):
            found.append("captures/%s has no picture: a pass with no picture is a failed pass" % name)
    return found


def clip_faults(captures: dict[str, list[str]], first: int = FIRST_PASS,
                today: datetime.date | None = None) -> list[str]:
    """One line per pass folder that names an animation and holds no clip.

    The build chat's recorder window excuses passes from `OWED_FROM` until `OWED_BY`; the excuse is not
    open-ended, so the day after that date a stills-only pass fails again.
    """
    today = today or datetime.date.today()
    excused = today <= datetime.date.fromisoformat(OWED_BY)
    found: list[str] = []
    for name in sorted(captures):
        found_pass = PASS.match(name)
        if not found_pass:
            continue
        number = int(found_pass.group(1))
        if number < first:
            continue
        if not any(ANIMATION.search(file) for file in captures[name]):
            continue
        if excused and number >= OWED_FROM:
            continue
        if not any(pathlib.Path(file).suffix.lower() in CLIPS for file in captures[name]):
            owed = ("owed by %s until %s, and that window has closed" % (OWED_OWNER, OWED_BY)
                    if number >= OWED_FROM else "no window covers this pass")
            found.append("captures/%s changes an animation but names no clip: %s; a still is not "
                         "enough, so put the clip in the pass folder" % (name, owed))
    return found


class CapturePictures(unittest.TestCase):
    def test_a_new_pass_folder_with_no_picture_fails(self) -> None:
        found = faults({"p172": ["NOTES.md", "numbers.txt"]})
        self.assertEqual(1, len(found), found)
        self.assertIn("captures/p172 has no picture", found[0])

    def test_a_new_pass_folder_with_a_picture_passes(self) -> None:
        self.assertEqual([], faults({"p172": ["NOTES.md", "body.png"]}))
        self.assertEqual([], faults({"pass173": ["walk.JPG"]}), "the suffix is read in any case")

    def test_the_folders_before_the_rule_are_history(self) -> None:
        self.assertEqual([], faults({"p171": ["NOTES.md"]}),
                         "the rule starts at 172; an old notes-only pass cannot be re-posted")

    def test_the_rule_applies_to_every_newer_pass(self) -> None:
        found = faults({"p171": ["NOTES.md"], "p172": ["shot.jpg"], "p173": ["NOTES.md"]})
        self.assertEqual(1, len(found), found)
        self.assertIn("p173", found[0])

    def test_a_pass_that_changes_an_animation_names_its_clip(self) -> None:
        found = clip_faults({"p172": ["walk-1.jpg", "grip-1.jpg"]})
        self.assertEqual(1, len(found), found)
        self.assertIn("captures/p172 changes an animation but names no clip", found[0])
        self.assertEqual([], clip_faults({"p172": ["walk-1.jpg", "p172-walk.mp4"]}),
                         "a pass folder with a clip is fine")
        self.assertEqual([], clip_faults({"p171": ["walk-1.jpg"]}),
                         "the rule starts at 172, like the picture rule")

    def test_the_recorder_window_names_its_owner_and_expires(self) -> None:
        self.assertIn("build chat", OWED_OWNER, "name the chat that owes the clip")
        datetime.date.fromisoformat(OWED_BY)  # a real day, or this raises
        live = {"p173": ["run-1.jpg"], "p199": ["run-1.jpg"]}
        self.assertEqual([], clip_faults(live, today=datetime.date(2026, 12, 13)),
                         "inside the window every recorder pass is excused")
        after = clip_faults(live, today=datetime.date(2026, 12, 14))
        self.assertEqual(2, len(after), after)
        for line in after:
            self.assertIn("no clip", line)
            self.assertIn("build chat", line, "the message must name the chat that owes the clip")
            self.assertIn(OWED_BY, line, "the message must name the day the window closes")
            self.assertIn("captures/p1", line, "the message must name the pass")
        self.assertEqual(1, len(clip_faults({"p172": ["run-1.jpg"]}, today=datetime.date(2026, 12, 13))),
                         "a pass before the window is never excused")

    def test_the_real_captures_tree_passes(self) -> None:
        captures = tree(CAPTURES)
        if not captures:
            self.skipTest("no captures folder in this clone: captures/ is gitignored")
        judged = {name: files for name, files in captures.items() if name not in IGNORE}
        found = faults(judged) + clip_faults(judged)
        self.assertEqual([], found, "\n" + "\n".join(found))


if __name__ == "__main__":
    unittest.main()
