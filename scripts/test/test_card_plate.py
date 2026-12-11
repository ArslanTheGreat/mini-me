"""Pass 107: the card plate and the tap page, checked from the source, not by eye.

The plate is drawn with fractions of the card, and every label is TextScaled, so the drawn height of a
line is its box height in pixels. This test reads the real fractions out of ``CardArt.luau`` and prints
the drawn height of the name, the pill text and the ability line at 320, 480 and 960 px wide. It fails
if any of them is under 9 px at 320, if a plate part is missing, or if a card art id is not 0.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD_ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
ROSTER = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Roster.luau"

# the card is 5 wide by 7 tall, so its height is 1.4 times its width
ASPECT = 1.4
WIDTHS = (320, 480, 960)
FLOOR_PX = 9.0


def source() -> str:
    return CARD_ART.read_text(encoding="utf-8")


def plate_fractions() -> dict[str, dict[str, float]]:
    """Pull the PLATE table out of the Luau source: name, role, rule, pill, line, bond, number."""
    text = source()
    block = re.search(r"local PLATE = \{(.*?)\n\}", text, re.S)
    if not block:
        raise AssertionError("CardArt.luau has no PLATE table")
    out: dict[str, dict[str, float]] = {}
    for key, body in re.findall(r"(\w+) = \{([^}]*)\}", block.group(1)):
        out[key] = {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", body)}
    top = re.search(r"top = ([0-9.]+)", block.group(1))
    if top:
        out["_top"] = {"top": float(top.group(1))}
    return out


def drawn_heights(width: int) -> dict[str, float]:
    """Drawn pixel height of each line at this card width."""
    f = plate_fractions()
    card_h = width * ASPECT
    plate_h = (1.0 - f["_top"]["top"]) * card_h
    return {
        "name": f["name"]["h"] * plate_h,
        "role": f["role"]["h"] * plate_h,
        "pill text": f["pill"]["h"] * plate_h * 0.88,
        "ability line": f["line"]["h"] * plate_h,
        "card number": f["number"]["h"] * card_h,
    }


class CardPlateTest(unittest.TestCase):
    def test_readability_table(self) -> None:
        rows = []
        for width in WIDTHS:
            h = drawn_heights(width)
            rows.append((width, h))
            print(
                "card %4d px wide: name %5.1f  role %5.1f  pill text %5.1f  ability line %5.1f  number %5.1f"
                % (width, h["name"], h["role"], h["pill text"], h["ability line"], h["card number"])
            )
        smallest = min(min(h.values()) for _, h in rows)
        print("smallest drawn text at any width: %.1f px (floor %.0f px at 320)" % (smallest, FLOOR_PX))
        self.assertGreaterEqual(
            min(drawn_heights(320).values()), FLOOR_PX, "a line is under 9 px at 320 wide"
        )

    def test_five_part_plate(self) -> None:
        text = source()
        for part in ('"Name"', '"Role"', '"Rule"', '"Ability pill"', '"Ability line"', '"Card number"'):
            self.assertIn(part, text, "the plate is missing %s" % part)
        self.assertIn("Enum.Font.Merriweather", text, "the name is not in the serif")
        self.assertIn("TextWrapped = false", text, "the name may wrap onto a second line")

    def test_tap_page(self) -> None:
        text = source()
        page = text[text.index("function CardArt.page") :]
        for part in ('"Name"', '"Ability pill"', '"Ability sentence"', '"Facts"'):
            self.assertIn(part, page, "the tap page is missing %s" % part)
        self.assertIn("g.ability", page, "the page does not print the whole ability sentence")

    def test_card_art_ids_are_zero(self) -> None:
        text = source()
        block = re.search(r"CardArt\.ART = \{(.*?)\n\}", text, re.S)
        self.assertIsNotNone(block, "CardArt.ART is missing")
        pairs = re.findall(r"(\w+) = (\d+)", block.group(1))
        self.assertEqual(len(pairs), 43, "CARD_ART must hold all 43 ids, found %d" % len(pairs))
        self.assertEqual({v for _, v in pairs}, {"0"}, "every id must be 0 until the art lands")

    def test_every_girl_has_five_colours(self) -> None:
        text = ROSTER.read_text(encoding="utf-8")
        rows = re.findall(r'\{ id = "(\w+)", heritage = "[^"]+", hair = Color3\.fromRGB\([^)]*\), cloth = Color3\.fromRGB\([^)]*\), '
                          r'skin = Color3\.fromRGB\([^)]*\), eye = Color3\.fromRGB\([^)]*\), trim = Color3\.fromRGB\([^)]*\) \}', text)
        self.assertEqual(len(rows), 43, "COLOURS must hold all 43 girls, found %d" % len(rows))
        for field in ("hairColour", "clothColour", "skinColour", "eyeColour", "trimColour"):
            self.assertIn("g.%s =" % field, text, "Roster does not set %s" % field)


if __name__ == "__main__":
    unittest.main(verbosity=2)
