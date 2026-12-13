"""`docs/BLENDER-KNOWLEDGE.md` must name every Blender page.

The day page fell behind once because nothing tied it to the record. This is the same guard for the
combined Blender page: a `docs/` page whose file name or first heading says Blender must be named in
`docs/BLENDER-KNOWLEDGE.md`, and so must each page the join was built from.

"About Blender" is the name or the title, not a mention in the body: the master spec and the day page
mention Blender without teaching it, and demanding a row for every one of those would make the guard
noise, not a rule.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
INDEX = DOCS / "BLENDER-KNOWLEDGE.md"

# The pages the join is built from. A new topic may add a row; it may not drop one.
JOINED = (
    "blender-standard.md",
    "blender-cookbook.md",
    "BLENDER-ANIMATIONS.md",
    "BLENDER-AND-TRENDS.md",
    "CLIP-POSES.md",
    "MOVE-CLIPS.md",
    "MOVE-POSE.md",
    "SWING-RETIME.md",
    "FOOT-IK.md",
    "LANDING.md",
    "PARKOUR.md",
    "PICKAXE-SWING-BLOCKER.md",
)

TITLE = re.compile(r"^#\s+(.*)$", re.MULTILINE)


def title(text: str) -> str:
    found = TITLE.search(text)
    return found.group(1) if found else ""


def is_about_blender(name: str, text: str) -> bool:
    return "blender" in name.lower() or "blender" in title(text).lower()


def unnamed(pages: dict[str, str], index: str) -> list[str]:
    """One line per Blender page the index does not name, and per joined page it drops."""
    missing = [name for name, text in pages.items()
               if is_about_blender(name, text) and name not in index]
    missing += [name for name in JOINED if name not in index and name in pages]
    return sorted(set(missing))


class BlenderKnowledge(unittest.TestCase):
    def setUp(self) -> None:
        self.index = INDEX.read_text(encoding="utf-8")

    def test_the_page_is_there(self) -> None:
        self.assertTrue(INDEX.exists(), "docs/BLENDER-KNOWLEDGE.md is missing")

    def test_every_blender_page_is_named(self) -> None:
        pages = {path.name: path.read_text(encoding="utf-8")
                 for path in sorted(DOCS.glob("*.md")) if path.name != INDEX.name}
        self.assertTrue(pages, "no docs pages found")
        found = unnamed(pages, self.index)
        self.assertEqual([], found,
                         "docs/BLENDER-KNOWLEDGE.md does not name: " + ", ".join(found))

    def test_a_new_blender_page_is_caught(self) -> None:
        found = unnamed({"BLENDER-UV.md": "# UVs for Roblox\n"}, self.index)
        self.assertEqual(["BLENDER-UV.md"], found, "a page whose name says Blender must be named")
        found = unnamed({"SHADING.md": "# Shading in Blender\n"}, self.index)
        self.assertEqual(["SHADING.md"], found, "a page whose title says Blender must be named")
        self.assertEqual([], unnamed({"NOTES.md": "# Notes\nWe used Blender once.\n"}, self.index),
                         "a passing mention is not a Blender page")

    def test_the_page_has_the_topics(self) -> None:
        heads = re.findall(r"^## (.+)$", self.index, re.MULTILINE)
        self.assertGreaterEqual(len(heads), 12, "the page must keep one section per topic")
        topics = ("triangle budget", "edge loops", "UVs", "export", "render",
                  "pose tables", "clip", "movement pose", "swing retime", "Foot IK",
                  "Landing", "parkour")
        for topic in topics:
            self.assertTrue(any(topic.lower() in head.lower() for head in heads),
                            "no section for %r" % topic)


if __name__ == "__main__":
    unittest.main()
