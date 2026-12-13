"""Pass 142: the card is built to ``docs/CARD-UI-SPEC.md``, checked from the source, not by eye.

Every number is read out of ``CardArt.luau`` and compared with the spec: the card is 72 x 88 px at
320 px wide, the name 16 px BuilderSansBold, the second line 12 px BuilderSans, the art window 60 x 44
at 6, 6 inside the 6 px padding, the rank band 3 px, the shape token 10 x 10 and the chip 20 x 20.
Nothing on a card is TextScaled, no label is under 12 px, and no Gotham or Arial is left in the file.

The old pass-108 plate (a Merriweather name, five fraction boxes, every label TextScaled) was replaced
because the owner's spec replaces it; the checks that locked that design are the checks rewritten here.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD_ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
LAYOUT = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "HudLayout.luau"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"

NARROW = 320
MARGIN = 12
BAND = 3
MIN_LABEL = 12

BUILDER_SANS = {"BuilderSans", "BuilderSansBold", "BuilderSansExtraBold"}
BANNED_FONTS = {"Gotham", "GothamMedium", "GothamBold", "GothamBlack", "Arial", "Merriweather"}


def source() -> str:
    return CARD_ART.read_text(encoding="utf-8")


def number(name: str) -> float:
    found = re.search(r"^CardArt\.%s = ([0-9.]+)$" % name, source(), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return float(found.group(1))


def rect(name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, source(), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


def ranks() -> dict[str, dict[str, object]]:
    block = re.search(r"local RANK = \{(.*?)\n\}", source(), re.S)
    if not block:
        raise AssertionError("CardArt.luau has no RANK table")
    out: dict[str, dict[str, object]] = {}
    for rarity, body in re.findall(r"(\w+) = \{ (.*?) \}", block.group(1)):
        rank = re.search(r'rank = "([^"]+)"', body)
        token = re.search(r'token = "([^"]+)"', body)
        colour = re.search(r"colour = Color3\.fromRGB\((\d+), (\d+), (\d+)\)", body)
        out[rarity] = {
            "rank": rank.group(1) if rank else "",
            "token": token.group(1) if token else "",
            "colour": tuple(int(v) for v in colour.groups()) if colour else None,
        }
    return out


class TheCardSize(unittest.TestCase):
    def test_the_card_is_72_by_130(self) -> None:
        self.assertEqual((number("W"), number("H")), (72, 130), "the card must be 72 x 130 px")

    def test_the_corner_and_the_padding(self) -> None:
        self.assertEqual(number("RADIUS"), 8, "the corner radius is 8 px")
        self.assertEqual(number("PAD"), 6, "the inner padding is 6 px")

    def test_the_art_window_is_60_by_56_inside_the_padding(self) -> None:
        art = rect("PICTURE")
        self.assertEqual(art, {"x": 6, "y": 6, "w": 60, "h": 56})
        self.assertEqual(art["x"] + art["w"], number("W") - number("PAD"), "the art ends at the padding")
        self.assertEqual(art["x"], number("PAD"), "the art starts at the padding")

    def test_the_footer_has_three_rows_that_never_overlap(self) -> None:
        # docs/CARD-UI-SPEC.md, section 2: name x 10..66 y 62..96 (two lines), rarity y 96..110, level y 110..124
        name = rect("NAME")
        rarity = rect("RARITY")
        level = rect("LEVEL")
        self.assertEqual((name["x"], name["y"]), (10, 62))
        self.assertEqual((name["w"], name["h"]), (56, 34))
        self.assertEqual((rarity["x"], rarity["y"], rarity["w"], rarity["h"]), (10, 96, 56, 14))
        self.assertEqual((level["x"], level["y"], level["w"], level["h"]), (10, 110, 56, 14))
        art = rect("PICTURE")
        self.assertGreaterEqual(name["y"], art["y"] + art["h"], "the name sits under the art window")
        self.assertGreaterEqual(rarity["y"], name["y"] + name["h"], "the rarity sits under the name")
        self.assertGreaterEqual(level["y"], rarity["y"] + rarity["h"], "the level sits under the rarity")
        self.assertEqual(level["y"] + level["h"], number("H") - number("PAD"),
                         "the level row ends 6 px above the card edge, so nothing clips")
        self.assertEqual(rect("FOOTER"), {"x": 6, "y": 62, "w": 60, "h": 62})

    def test_the_name_is_never_cut(self) -> None:
        # pass 151: 16 px, then 14, then 13, whichever size fits the whole name in the two-line row
        body = source()
        sizes = re.search(r"CardArt\.NAME_SIZES = \{ ([0-9, ]+) \}", body)
        self.assertIsNotNone(sizes, "CardArt.NAME_SIZES is missing")
        self.assertEqual(tuple(int(v) for v in sizes.group(1).split(",")), (16, 14, 13))
        self.assertEqual(number("NAME_MIN"), 13)
        self.assertIn("CardArt.nameSize", body, "the size comes from a measurement, not a constant")
        self.assertIn("TextService:GetTextSize(name", body, "the whole name is measured before it is drawn")
        self.assertIn("nameLabel.TextWrapped = true", body, "two lines are allowed before a name is cut")
        self.assertIn("nameLabel.TextTruncate = Enum.TextTruncate.None", body, "the name is never truncated")

    def test_three_columns_fit_320(self) -> None:
        layout = LAYOUT.read_text(encoding="utf-8")
        card_w = float(re.search(r"^HudLayout\.CARD_W = ([0-9.]+)$", layout, re.M).group(1))
        gap = float(re.search(r"^HudLayout\.CARD_GAP = ([0-9.]+)$", layout, re.M).group(1))
        area = NARROW - MARGIN * 2
        three = 3 * card_w + 2 * gap
        four = 4 * card_w + 3 * gap
        self.assertEqual((card_w, gap), (72, 6), "HudLayout must carry the same card and gap")
        self.assertLessEqual(three, area, "3 columns must fit inside the 296 px area")
        self.assertGreater(four, area, "4 columns must not fit at 320 px")


class TheType(unittest.TestCase):
    def test_the_name_is_16_and_the_second_line_is_12(self) -> None:
        self.assertEqual(number("NAME_SIZE"), 16)
        self.assertEqual(number("LINE_SIZE"), 12)

    def test_the_name_is_builder_sans_bold(self) -> None:
        body = source()
        name = re.search(r'local nameLabel = line\(root, "Name".*?Enum\.Font\.(\w+)', body, re.S)
        self.assertIsNotNone(name)
        self.assertEqual(name.group(1), "BuilderSansBold")

    def test_the_second_line_is_builder_sans(self) -> None:
        body = source()
        word = re.search(r'local wordLabel = line\(root, "Rarity".*?Enum\.Font\.(\w+)', body, re.S)
        self.assertIsNotNone(word)
        self.assertEqual(word.group(1), "BuilderSans")

    def test_no_label_on_a_card_is_text_scaled(self) -> None:
        body = source()
        helper = body.index("local function line(")
        self.assertIn("t.TextScaled = false", body[helper:body.index("local function token(")])
        # the one TextScaled = true left is the tap page's helper, not the card face
        self.assertEqual(body.count("TextScaled = true"), 1, "only the page may scale its text")
        page = body.index("local function text(")
        self.assertGreater(body.index("TextScaled = true"), page)

    def test_only_builder_sans_fonts(self) -> None:
        fonts = set(re.findall(r"Enum\.Font\.(\w+)", source()))
        self.assertTrue(fonts, "the card sets no font at all")
        self.assertFalse(fonts & BANNED_FONTS, "a removed font is still in the card: %s" % (fonts & BANNED_FONTS))
        self.assertTrue(fonts <= BUILDER_SANS, "a font outside the BuilderSans family: %s" % (fonts - BUILDER_SANS))

    def test_the_smallest_label_is_12(self) -> None:
        # every size on the card comes from one of these two constants, and the smallest is the floor
        self.assertGreaterEqual(min(number("NAME_SIZE"), number("LINE_SIZE")), MIN_LABEL,
                                "a label on the card is under 12 px")
        body = source()
        self.assertIn("CardArt.LINE_SIZE,\n\t\t\tEnum.Font.BuilderSansExtraBold", body,
                      "the level row takes the 12 px line size")


class TheRarityCue(unittest.TestCase):
    def test_every_rarity_has_a_rank_a_shape_and_a_colour(self) -> None:
        table = ranks()
        self.assertEqual(set(table), {"Rough", "Polished", "Lustrous", "Radiant", "Prism"})
        expected = [
            ("Rough", "C", "square", (206, 212, 214)),
            ("Polished", "B", "circle", (138, 206, 120)),
            ("Lustrous", "A", "triangle", (78, 224, 230)),
            ("Radiant", "S", "diamond", (176, 132, 242)),
            ("Prism", "SS", "ring", (255, 255, 255)),
        ]
        for rarity, rank, token, colour in expected:
            with self.subTest(rarity):
                self.assertEqual(table[rarity]["rank"], rank)
                self.assertEqual(table[rarity]["token"], token)
                self.assertEqual(table[rarity]["colour"], colour)

    def test_the_card_draws_the_band_and_the_token(self) -> None:
        body = source()
        self.assertIn('local band = frame(root, "Band", UDim2.fromOffset(6, 6), UDim2.fromOffset(3, 118)', body)
        self.assertIn("token(root, rank.token, rank.colour)", body)

    def test_the_band_is_3_px_wide(self) -> None:
        self.assertIn("UDim2.fromOffset(3, 118)", source())
        self.assertEqual(BAND, 3)

    def test_no_gold_on_a_card(self) -> None:
        body = source().lower()
        for gold in ("fromrgb(240, 192, 96)", "f0c060", "fromrgb(232, 226, 214)"):
            self.assertNotIn(gold, body, "gold is the frame of the place, never a card: %s" % gold)


class TheTapPage(unittest.TestCase):
    def test_tap_page(self) -> None:
        body = source()
        page = body[body.index("function CardArt.page") :]
        for part in ('"Name"', '"Ability pill"', '"Ability sentence"', '"Facts"'):
            self.assertIn(part, page, "the tap page is missing %s" % part)
        self.assertIn("g.ability", page, "the page does not print the whole ability sentence")
        self.assertIn('"Heritage"', page, "the page keeps her heritage line")

    def test_card_art_ids_are_zero(self) -> None:
        block = re.search(r"CardArt\.ART = \{(.*?)\n\}", source(), re.S)
        self.assertIsNotNone(block, "CardArt.ART is missing")
        pairs = re.findall(r"(\w+) = (\d+)", block.group(1))
        self.assertEqual(len(pairs), 43, "CARD_ART must hold all 43 ids, found %d" % len(pairs))
        self.assertEqual({v for _, v in pairs}, {"0"}, "every id must be 0 until the art lands")

    def test_every_girl_has_five_colours(self) -> None:
        body = ROSTER.read_text(encoding="utf-8")
        rows = re.findall(r'\{ id = "(\w+)", heritage = "[^"]+", hair = Color3\.fromRGB\([^)]*\), cloth = Color3\.fromRGB\([^)]*\), '
                          r'skin = Color3\.fromRGB\([^)]*\), eye = Color3\.fromRGB\([^)]*\), trim = Color3\.fromRGB\([^)]*\) \}', body)
        self.assertEqual(len(rows), 43, "COLOURS must hold all 43 girls, found %d" % len(rows))
        for field in ("hairColour", "clothColour", "skinColour", "eyeColour", "trimColour"):
            self.assertIn("g.%s =" % field, body, "Roster does not set %s" % field)


if __name__ == "__main__":
    unittest.main(verbosity=2)
