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

# A red nobody can act on is noise. This pass is excused because the clip is coming and the owner and
# the date are written down. Delete a row the day its clip lands; add no row without both.
OWED_CLIPS = {
    "p173": "the build chat, by 2026-12-13, from the 30 fps recorder it is making; the clip replaces "
            "the three stills in captures/p173/",
    "p174": "the build chat, by 2026-12-13, from the same recorder; the clip replaces the two sprint "
            "stills in captures/p174/",
    "p175": "the build chat, by 2026-12-13, from the same recorder; the clip replaces the stills in "
            "captures/p175/",
}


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


def clip_faults(captures: dict[str, list[str]], first: int = FIRST_PASS) -> list[str]:
    """One line per pass folder that names an animation and holds no clip."""
    found: list[str] = []
    for name in sorted(captures):
        found_pass = PASS.match(name)
        if not found_pass or int(found_pass.group(1)) < first:
            continue
        if not any(ANIMATION.search(file) for file in captures[name]):
            continue
        if name in OWED_CLIPS:
            continue
        if not any(pathlib.Path(file).suffix.lower() in CLIPS for file in captures[name]):
            found.append("captures/%s changes an animation but names no clip: a still is not enough, "
                         "anything that moves needs a clip in the pass folder" % name)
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

    def test_an_owed_clip_names_its_owner_and_its_date(self) -> None:
        for name, why in OWED_CLIPS.items():
            self.assertRegex(why, r"build chat", "%s: name the chat that owes the clip" % name)
            self.assertRegex(why, r"\d{4}-\d{2}-\d{2}", "%s: name the day the clip is due" % name)
        self.assertEqual([], clip_faults({"p173": ["run-1.jpg", "idle-1.jpg"]}), "p173 is excused by name")
        self.assertEqual(1, len(clip_faults({"p199": ["run-1.jpg"]})),
                         "only the passes named in OWED_CLIPS are excused")

    def test_the_real_captures_tree_passes(self) -> None:
        captures = tree(CAPTURES)
        if not captures:
            self.skipTest("no captures folder in this clone: captures/ is gitignored")
        found = faults(captures) + clip_faults(captures)
        self.assertEqual([], found, "\n" + "\n".join(found))


if __name__ == "__main__":
    unittest.main()
