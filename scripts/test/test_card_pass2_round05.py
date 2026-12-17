"""Pass 2 round 5: right-side rank badge in the rarity strip mirrors card game attribute badges."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARD = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARD.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    m = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not m:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", m.group(1))}


class CardPass2Round05(unittest.TestCase):
    def test_rank_badge_fits_right_of_rarity_word(self) -> None:
        badge = rect("RANK_BADGE")
        strip = rect("RARITY_BAR")
        word = rect("RARITY")
        self.assertEqual(badge, {"x": 72, "y": 91, "w": 14, "h": 14})
        self.assertGreaterEqual(badge["x"], word["x"])
        self.assertLessEqual(badge["x"] + badge["w"], strip["x"] + strip["w"] - 4)
        self.assertEqual(badge["y"], strip["y"])
        self.assertEqual(badge["h"], strip["h"])
        self.assertLessEqual(word["x"] + 8 * 7.2, badge["x"], "longest rarity word clears the badge")
        body = src()
        self.assertIn('local rankBadge = line(root, "Rank", CardArt.RANK_BADGE.x, CardArt.RANK_BADGE.y, CardArt.RANK_BADGE.w, CardArt.RANK_BADGE.h,',
                      body)
        self.assertIn("CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, rank.colour, rank.rank, true)", body)
        self.assertIn("rankBadge.ZIndex = 5", body)
        for r in ("C", "B", "A", "S", "SS"):
            self.assertIn('rank = "%s"' % r, body)
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
