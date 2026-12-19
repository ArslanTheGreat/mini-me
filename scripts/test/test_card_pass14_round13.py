"""Pass 14 round 13: the binder scroll area gets a quiet stone rim so the card grid reads as a framed panel at 320 px."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


class CardPass14Round13(unittest.TestCase):
    def test_scroll_rim(self) -> None:
        body = CLIENT.read_text(encoding="utf-8")
        clean = (
            'local scrollRim = Instance.new("UIStroke")\n'
            'scrollRim.Name = "Scroll rim"\n'
            'scrollRim.Color = Color3.fromRGB(110, 103, 92)\n'
            'scrollRim.Thickness = 1\n'
            'scrollRim.Transparency = 0.6\n'
            'scrollRim.ApplyStrokeMode = Enum.ApplyStrokeMode.Border\n'
            'scrollRim.Parent = scroll'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('scroll.Parent = page'), body.index(clean))
        self.assertLess(body.index(clean), body.index('local scrollList = Instance.new("UIListLayout")'))
        self.assertEqual(body.count('"Scroll rim"'), 1)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
