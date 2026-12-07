"""The concept-art gallery must stay present and clearly labeled as non-gameplay."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems" / "art"
README = ROOT / "projects" / "hidden-gems" / "README.md"

STILLS = (
    "mica-portrait.jpg",
    "sable-portrait.jpg",
    "cinder-portrait.jpg",
    "halcyon-portrait.jpg",
    "mica-mining-key-art.jpg",
)


class ConceptArtTests(unittest.TestCase):
    def test_stills_are_real_jpegs(self) -> None:
        for name in STILLS:
            path = ART / name
            self.assertTrue(path.is_file(), name)
            self.assertGreater(path.stat().st_size, 20_000, name)
            self.assertTrue(path.read_bytes().startswith(b"\xff\xd8\xff"), name)

    def test_teaser_is_a_real_gif(self) -> None:
        path = ART / "hidden-gems-concept-teaser.gif"
        self.assertTrue(path.is_file())
        self.assertGreater(path.stat().st_size, 500_000)
        self.assertIn(path.read_bytes()[:6], (b"GIF87a", b"GIF89a"))

    def test_readme_calls_the_art_concept_art(self) -> None:
        text = README.read_text(encoding="utf-8")
        self.assertIn("Concept art (not in-game screenshots)", text)
        self.assertIn("mica-mining-key-art.jpg", text)
        for name in STILLS:
            self.assertIn(name, text)
        self.assertIn("art/README.md", text)
        self.assertIn("concept-teaser-poster.jpg", text)

    def test_every_readme_art_link_resolves(self) -> None:
        text = README.read_text(encoding="utf-8")
        links = set(re.findall(r"\((art/[^)]+)\)", text))
        self.assertIn("art/hidden-gems-concept-teaser.gif", links)
        self.assertIn("art/concept-teaser-poster.jpg", links)
        for link in links:
            self.assertTrue((README.parent / link).is_file(), link)

    def test_teaser_builder_compiles(self) -> None:
        script = ART / "make_teaser.py"
        source = script.read_text(encoding="utf-8")
        compile(source, str(script), "exec")
        self.assertIn("optimize=True", source)
        self.assertIn("CONCEPT ART · NOT GAMEPLAY", source)

    def test_art_readme_keeps_the_non_gameplay_label(self) -> None:
        text = (ART / "README.md").read_text(encoding="utf-8")
        self.assertIn("Nothing here is a screenshot", text)
        self.assertIn("concept art", text.lower())
        self.assertIn("make_teaser.py", text)
        prompts = (ART / "ART_PROMPTS.md").read_text(encoding="utf-8")
        self.assertIn("not screenshots", prompts)
        self.assertIn("make_teaser.py", prompts)


if __name__ == "__main__":
    unittest.main()
