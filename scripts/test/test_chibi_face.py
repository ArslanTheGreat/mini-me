"""Pass 107: the chibi face rules, checked as numbers in the source, not by eye.

The brief fixes the proportions: eye height a third to a half of the head, eyes set low, a gap of 0.8 eye
widths, one lash per eye, blush on the cheek, mouth under the eyes, fringe across the brow, and the face on
the FRONT of the head. These tests read src/shared/Chibi.luau and fail loudly when a number drifts.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHIBI = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Chibi.luau"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"


def source() -> str:
    return CHIBI.read_text(encoding="utf-8")


def number(pattern: str, text: str) -> float:
    match = re.search(pattern, text)
    if not match:
        raise AssertionError(f"pattern not found in Chibi.luau: {pattern}")
    return float(match.group(1))


class ChibiFaceNumbers(unittest.TestCase):
    def setUp(self) -> None:
        self.text = source()
        self.head = number(r"Chibi\.HEAD\s*=\s*([0-9.]+)", self.text)
        self.eye = number(r"local eyeH = headSize \* ([0-9.]+)", self.text)
        self.eye_w = number(r"local eyeW = eyeH \* ([0-9.]+)", self.text)
        self.gap = number(r"local gap = eyeW \* ([0-9.]+)", self.text)
        self.eye_dy = number(r"local eyeDy = -headSize \* ([0-9.]+)", self.text)

    def test_eye_height_is_between_a_third_and_a_half_of_the_head(self) -> None:
        self.assertGreaterEqual(self.eye, 1 / 3, "eye height is under a third of the head")
        self.assertLessEqual(self.eye, 1 / 2, "eye height is over half the head")

    def test_eyes_are_set_low(self) -> None:
        self.assertGreater(self.eye_dy, 0, "eye centre must sit below the head centre")

    def test_gap_is_point_eight_eye_widths(self) -> None:
        self.assertAlmostEqual(self.gap, 0.80, places=3)

    def test_one_lash_per_eye_and_no_nose(self) -> None:
        self.assertEqual(self.text.count('"Chibi lash"'), 1, "there must be one lash shape, made once per eye")
        self.assertNotIn('"Chibi nose"', self.text, "there must be no nose")

    def test_blush_is_on_the_cheek_and_mouth_under_the_eyes(self) -> None:
        blush = number(r'onFace\(s \* headSize \* ([0-9.]+), eyeDy - headSize \* ([0-9.]+)', self.text)
        self.assertGreater(blush, 0.2, "blush must sit outside the eye, on the cheek")
        mouth = re.search(r'"Chibi mouth".*?onFace\(0, eyeDy - headSize \* ([0-9.]+)', self.text, re.S)
        self.assertIsNotNone(mouth, "mouth must be placed under the eyes")
        self.assertGreater(float(mouth.group(1)), 0)

    def test_fringe_sits_above_the_eyes(self) -> None:
        match = re.search(r'"Chibi fringe".*?at\(0, headSize \* ([0-9.]+)', self.text, re.S)
        self.assertIsNotNone(match, "fringe must be placed on the brow")
        fringe = float(match.group(1))
        self.assertGreater(fringe, self.eye_dy + self.eye * 0.5, "fringe must clear the top of the eyes")

    def test_face_and_hair_turn_with_the_model(self) -> None:
        """The +Z / -Z mix-up: every face and hair offset must go through the model rotation."""
        face = self.text[self.text.index("local function face("):self.text.index("local function hair(")]
        hair = self.text[self.text.index("local function hair("):self.text.index("-- ---------------------------------------------------------------- the prop")]
        self.assertIn("* rot *", face, "face offsets must be rotated into the model frame")
        self.assertIn("* rot *", hair, "hair offsets must be rotated into the model frame")
        self.assertNotIn("centre.X + dx", face, "face must not place parts on world axes")
        self.assertIn("local rot = cf - cf.Position", self.text, "build must pass the model rotation")

    def test_height_is_two_studs(self) -> None:
        body_top = number(r"local bodyTop = ([0-9.]+) \* s", self.text)
        self.assertAlmostEqual(body_top + self.head, 2.0, delta=0.1)


class ChibiColours(unittest.TestCase):
    def test_chibi_reads_the_five_colours(self) -> None:
        text = source()
        for field in ("hairColour", "clothColour", "skinColour", "eyeColour", "trimColour"):
            self.assertIn(field, text, f"Chibi.build must read {field}")

    def test_roster_has_five_colours_for_every_girl(self) -> None:
        text = ROSTER.read_text(encoding="utf-8")
        rows = re.findall(r"\{ id = \"(\w+)\", heritage = \"[^\"]+\", hair = .*?trim = Color3\.fromRGB\(\d+, \d+, \d+\) \}", text)
        self.assertEqual(len(rows), 43, f"expected 43 colour rows, found {len(rows)}")
        self.assertEqual(len(set(rows)), 43, "colour rows must be unique per girl")


if __name__ == "__main__":
    unittest.main()


class ChibiSkin(unittest.TestCase):
    """Pass 108: her skin is hers alone, and it must land on every bare part."""

    def test_bare_parts_use_her_own_skin(self) -> None:
        text = CHIBI.read_text(encoding="utf-8")
        for name in ("Chibi head", "Chibi ear", "Chibi arm", "Chibi hand", "Chibi leg"):
            block = text[text.index(f'"{name}"'):]
            block = block[: block.index("Enum.PartType")]
            self.assertIn("skin", block, f"{name} must use her own skin colour")

    def test_no_skin_colour_is_a_family_colour(self) -> None:
        import json

        rows = json.loads((ROOT / "research" / "cards" / "palettes.json").read_text(encoding="utf-8"))
        families = {}
        for row in rows:
            families.setdefault(row["family"], set()).add(row["trim"].lower())
        for row in rows:
            self.assertNotIn(row["skin"].lower(), families[row["family"]],
                             f"{row['id']}: her skin equals her family trim")

    def test_heritage_is_on_every_row(self) -> None:
        import json

        rows = json.loads((ROOT / "research" / "cards" / "palettes.json").read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 43)
        for row in rows:
            self.assertTrue(row.get("heritage"), f"{row['id']} has no heritage")
