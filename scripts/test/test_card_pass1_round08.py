"""Pass 1 round 8: framed text box under the rarity strip, with the ability name line.

TEXT_BOX is 84 x 28 at 6, 106 (down to the 134 inner pad); ABILITY is 76 x 13 at 10, 107;
STAT is 76 x 13 at 10, 121. The box has a 1 px border and its first line is the short ability
name from abilityParts(g) at 12 px BuilderSansBold.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


def rect(name: str) -> dict[str, float]:
    found = re.search(r"^CardArt\.%s = \{ ([^}]+) \}$" % name, src(), re.M)
    if not found:
        raise AssertionError("CardArt.%s is missing" % name)
    return {k: float(v) for k, v in re.findall(r"(\w+) = ([0-9.]+)", found.group(1))}


class CardPass1Round08(unittest.TestCase):
    def test_text_box_ability_and_stat_rects_fit_the_card(self) -> None:
        box = rect("TEXT_BOX")
        ability = rect("ABILITY")
        stat = rect("STAT")
        self.assertEqual(box, {"x": 6, "y": 106, "w": 84, "h": 28})
        self.assertEqual(ability, {"x": 10, "y": 107, "w": 76, "h": 13})
        self.assertEqual(stat, {"x": 10, "y": 121, "w": 76, "h": 13})
        self.assertEqual(box["y"] + box["h"], 140 - 6, "box ends on the inner bottom pad")
        self.assertLessEqual(ability["y"] + ability["h"], stat["y"], "ability row sits over the stat row")
        self.assertLessEqual(stat["y"] + stat["h"], box["y"] + box["h"])
        for row in (ability, stat):
            self.assertGreaterEqual(row["x"], box["x"])
            self.assertLessEqual(row["x"] + row["w"], box["x"] + box["w"])

    def test_text_box_frame_and_border_are_built_under_the_band(self) -> None:
        body = src()
        self.assertIn('local textBox = frame(root, "Text box", UDim2.fromOffset(CardArt.TEXT_BOX.x, CardArt.TEXT_BOX.y),',
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.TEXT_BOX.w, CardArt.TEXT_BOX.h), TEXT_BOX_INK)", body)
        self.assertIn('textBoxEdge.Name = "Text box edge"', body)
        self.assertIn("textBoxEdge.Color = FRAME_RIM", body)
        self.assertIn("textBoxEdge.Thickness = 1", body)
        self.assertIn("textBoxEdge.ApplyStrokeMode = Enum.ApplyStrokeMode.Border", body)
        strip = body.index('local rarityStrip = frame(root, "Rarity strip"')
        box = body.index('local textBox = frame(root, "Text box"')
        band = body.index('local band = frame(root, "Band"')
        self.assertLess(strip, box)
        self.assertLess(box, band)
        self.assertIn("local TEXT_BOX_INK = Color3.fromRGB(22, 19, 17)", body)

    def test_ability_line_uses_the_short_ability_name(self) -> None:
        body = src()
        self.assertIn("local attackName, attackText = abilityParts(g)", body)
        self.assertIn('local attackLabel = line(root, "Ability", CardArt.ABILITY.x, CardArt.ABILITY.y, CardArt.ABILITY.w, CardArt.ABILITY.h,',
                      body)
        self.assertIn("CardArt.LINE_SIZE, Enum.Font.BuilderSansBold, PAPER, attackName)", body)
        self.assertIn("attackLabel.ZIndex = 5", body)
        self.assertIn("_ = attackText", body)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
