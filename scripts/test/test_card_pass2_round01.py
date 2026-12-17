"""Pass 2 round 1: 1 px rule between the ability row and the stat row in the text box."""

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


class CardPass2Round01(unittest.TestCase):
    def test_text_rule_sits_between_ability_and_stat(self) -> None:
        rule = rect("TEXT_RULE")
        ability = rect("ABILITY")
        stat = rect("STAT")
        box = rect("TEXT_BOX")
        self.assertEqual(rule, {"x": 10, "y": 120, "w": 76, "h": 1})
        self.assertEqual(rule["y"], ability["y"] + ability["h"])
        self.assertEqual(rule["y"] + rule["h"], stat["y"])
        self.assertGreaterEqual(rule["x"], box["x"])
        self.assertLessEqual(rule["x"] + rule["w"], box["x"] + box["w"])
        self.assertIn('local textRule = frame(root, "Text rule", UDim2.fromOffset(CardArt.TEXT_RULE.x, CardArt.TEXT_RULE.y),',
                      src())
        self.assertIn("UDim2.fromOffset(CardArt.TEXT_RULE.w, CardArt.TEXT_RULE.h), FRAME_INK)", src())
        self.assertIn("textRule.ZIndex = 4", src())
        self.assertEqual(CARD.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
