"""Pass 1 round 17: getNameSize is measured inside pcall, sanitises the name and uses NAME rect.

A TextService error, a bad return, an empty name or control characters can never crash the card
or make a name wider than the 76 x 32 title bar row. The label stays BuilderSansBold, wrapped,
never truncated and vertically centred.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CARDART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


def src() -> str:
    return CARDART.read_text(encoding="utf-8")


class CardPass1Round17(unittest.TestCase):
    def test_name_size_measurement_is_sanitised_and_guarded(self) -> None:
        body = src()
        block = body[body.index("getNameSize = function"):body.index("CardArt.nameSize = getNameSize")]
        self.assertIn('local safe = string.gsub(tostring(name or ""), "%c+", " ")', block)
        self.assertIn('if safe == "" then\n\t\treturn CardArt.NAME_MIN\n\tend', block)
        self.assertIn("local ok, size = pcall(function()", block)
        self.assertIn('local TextService = game:GetService("TextService")', block)
        self.assertIn("for _, candidate in ipairs(CardArt.NAME_SIZES) do", block)
        self.assertIn("TextService:GetTextSize(safe, candidate, Enum.Font.BuilderSansBold,", block)
        self.assertIn("Vector2.new(CardArt.NAME.w, 1000)", block)
        self.assertIn("bounds.X <= CardArt.NAME.w + 0.5 and bounds.Y <= CardArt.NAME.h + 0.5 and widest <= CardArt.NAME.w + 0.5",
                      block)
        self.assertIn("return candidate", block)
        self.assertIn('if ok and type(size) == "number" and size >= CardArt.NAME_MIN and size <= CardArt.NAME_SIZE then\n\t\treturn size\n\tend',
                      block)
        self.assertIn("return CardArt.NAME_MIN", block)

    def test_name_label_keeps_wrap_centre_and_title_rule(self) -> None:
        body = src()
        self.assertIn("nameLabel.TextWrapped = true", body)
        self.assertIn("nameLabel.TextTruncate = Enum.TextTruncate.None", body)
        self.assertIn("nameLabel.TextYAlignment = Enum.TextYAlignment.Center", body)
        self.assertIn("local titleRule = frame(root, \"Title rule\", UDim2.fromOffset(CardArt.TITLE_RULE.x, CardArt.TITLE_RULE.y),",
                      body)
        self.assertIn("UDim2.fromOffset(CardArt.TITLE_RULE.w, CardArt.TITLE_RULE.h), FRAME_RIM)", body)
        self.assertIn("titleRule.ZIndex = 2", body)
        self.assertEqual(CARDART.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
