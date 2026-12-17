"""Pass 1 round 2: widen the card face to 96 x 140 (Yu-Gi-Oh! ratio) and move the art window.

The old face was 72 x 130 (0.554 width over height), which read as a thin tile. The new face
is 96 x 140 (0.686, like Yu-Gi-Oh! and close to Pokemon 0.716). No portrait code changes here.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_CARDART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"
CONTRACT = ROOT / "docs" / "UI-CONTRACT.md"


def source() -> str:
    return CARDART.read_text(encoding="utf-8")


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


class CardPass1Round02(unittest.TestCase):
    def test_the_card_is_wider_on_the_yugioh_ratio(self) -> None:
        w, h = number("W"), number("H")
        self.assertEqual((w, h), (96, 140), "the floating card is 96 x 140")
        self.assertGreaterEqual(w / h, 0.68, "wider than the old 72 x 130 (0.554)")
        self.assertLessEqual(w / h, 0.72, "no wider than a Pokemon card (0.716)")

    def test_the_art_window_is_wider_under_a_top_title_bar(self) -> None:
        self.assertEqual(rect("PICTURE"), {"x": 6, "y": 40, "w": 84, "h": 50})
        art = rect("PICTURE")
        self.assertEqual(art["x"], number("PAD"))
        self.assertEqual(art["x"] + art["w"], number("W") - number("PAD"), "art spans inner width")
        self.assertGreaterEqual(art["y"], number("PAD") + 30, "a title bar band sits above the art")

    def test_the_contract_record_and_map_copy_follow(self) -> None:
        contract = CONTRACT.read_text(encoding="utf-8")
        self.assertRegex(contract, r"\| card-art \| 84 x 50 at 6, 40 \|")
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP_CARDART.read_text(encoding="utf-8"),
                         "BETA and map CardArt must stay byte-identical")


if __name__ == "__main__":
    unittest.main(verbosity=2)
