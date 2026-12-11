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
        match = re.search(r'"Chibi fringe".*?onSkull\(headSize \* fx, headSize \* ([0-9.]+)', self.text, re.S)
        self.assertIsNotNone(match, "fringe must be placed on the brow")
        fringe = float(match.group(1))
        self.assertGreater(fringe, -self.eye_dy + self.eye * 0.5, "fringe must clear the top of the eyes")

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


class ChibiFacePass110(unittest.TestCase):
    """Pass 110: the seven faults from captures/p109/face-review.md, as numbers in the source."""

    def setUp(self) -> None:
        self.text = source()
        self.head = number(r"Chibi\.HEAD\s*=\s*([0-9.]+)", self.text)
        self.eye = number(r"local eyeH = headSize \* ([0-9.]+)", self.text)
        self.eye_w = number(r"local eyeW = eyeH \* ([0-9.]+)", self.text)
        self.gap = number(r"local gap = eyeW \* ([0-9.]+)", self.text)
        self.eye_dy = number(r"local eyeDy = -headSize \* ([0-9.]+)", self.text)

    def test_iris_and_pupil_sit_in_front_of_the_white(self):
        iris = re.search(r'"Chibi iris".*?Vector3\.new\([^)]*?eyeH \* ([0-9.]+)\)[^)]*?onFace\(dx, eyeDy, eyeH \* ([0-9.]+)\)',
                         self.text, re.S)
        self.assertIsNotNone(iris, "iris must be a part with a depth and an out offset")
        depth = float(iris.group(1))
        centre = float(iris.group(2))
        front = centre - depth / 2
        self.assertGreater(front, 0.5, f"iris back face must clear the white front (0.5): got {front:.3f}")
        pupil = re.search(r'"Chibi pupil".*?onFace\([^,]+,[^,]+, eyeH \* ([0-9.]+)\)', self.text, re.S)
        self.assertIsNotNone(pupil, "pupil must have an out offset")
        self.assertGreater(float(pupil.group(1)), centre, "pupil must sit in front of the iris")

    def test_eyes_are_low_and_inside_the_outline(self):
        self.assertAlmostEqual(self.eye_dy, 0.12, places=3, msg="eye centre must be -0.12 of the head")
        self.assertAlmostEqual(self.eye_w, 0.80, places=3, msg="eyeW must be 0.80 of eyeH")
        # in head units: eyeH = 0.34, eyeW = 0.80 * eyeH, gap = 0.80 * eyeW
        eye_w_head = self.eye_w * self.eye
        offset_head = eye_w_head * (self.gap + 1) / 2
        outer = offset_head + eye_w_head / 2
        self.assertLess(outer, 0.40, f"eye outer edge must stay inside 0.40 of the head: got {outer:.3f}")

    def test_mouth_is_a_short_line(self):
        mouth = re.search(r'"Chibi mouth", Vector3\.new\(headSize \* ([0-9.]+), headSize \* ([0-9.]+)', self.text)
        self.assertIsNotNone(mouth, "mouth must be sized from the head")
        self.assertAlmostEqual(float(mouth.group(1)), 0.10, places=3, msg="mouth width must be 0.10 of the head")
        self.assertLessEqual(float(mouth.group(2)), 0.05, "mouth must be a thin line, not a bar")

    def test_blush_moved_down_and_out(self):
        blush = re.search(r'"Chibi blush".*?onFace\(s \* headSize \* ([0-9.]+), eyeDy - headSize \* ([0-9.]+)',
                          self.text, re.S)
        self.assertIsNotNone(blush, "blush must be placed on the cheek")
        self.assertAlmostEqual(float(blush.group(1)), 0.34, places=3, msg="blush must sit 0.34 of the head out")
        self.assertAlmostEqual(float(blush.group(2)), 0.20, places=3, msg="blush must sit 0.20 below the eye")

    def test_fringe_is_a_curved_band_on_the_skull(self):
        self.assertNotIn('"Chibi fringe", Vector3.new(headSize * 1.00', self.text, "the old flat slab must be gone")
        fringe = re.search(r'"Chibi fringe", Vector3\.new\(headSize \* (\w+), headSize \* ([0-9.]+)', self.text)
        self.assertIsNotNone(fringe, "fringe must be built from lenses")
        self.assertNotIn("0.34", fringe.group(0), "fringe lens must be no wider than 0.34 of the head")
        band = re.search(r'"Chibi fringe".*?onSkull\(headSize \* fx, headSize \* ([0-9.]+)', self.text, re.S)
        self.assertIsNotNone(band, "fringe must sit on the skull curve, not on a flat plane")
        eye_top = -self.eye_dy + self.eye * 0.5
        self.assertGreater(float(band.group(1)), eye_top, "fringe must clear the top of the eyes")

    def test_hair_covers_the_sides_of_the_skull(self):
        self.assertIn('"Chibi hair side"', self.text, "there must be a side panel each way")
        cap = re.search(r'"Chibi hair cap", Vector3\.new\(headSize \* ([0-9.]+)', self.text)
        self.assertIsNotNone(cap, "the cap must be sized from the head")
        self.assertGreater(float(cap.group(1)), 1.05, "the cap must be wider than the skull")

    def test_each_arm_has_a_shoulder(self):
        self.assertIn('"Chibi shoulder"', self.text, "each arm must have a shoulder part")
        block = self.text[self.text.index('"Chibi shoulder"'):]
        block = block[: block.index("Enum.PartType")]
        self.assertIn("cloth", block, "the shoulder must wear her cloth colour")
        self.assertGreaterEqual(len(re.findall(r'"Chibi arm"', self.text)), 1, "the arm hangs from the shoulder")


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
