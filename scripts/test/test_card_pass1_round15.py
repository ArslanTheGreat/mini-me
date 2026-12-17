"""Pass 1 round 15: the party edge stack uses CardArt.W / CardArt.H, not HudLayout's old sizes.

Edge box is CardArt.W + 4 by CardArt.H + 4; each slot is CardArt.W by CardArt.H, stacked 20 px
under the title with a 10 px gap. HudLayout is read-only and is no longer read for card sizes in
this client. The tap swap button and CardArt.draw call stay.
"""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GirlCardsClient.luau"
MAP_CLIENT = ROOT / "projects" / "hidden-gems" / "Client" / "GirlCardsClient.luau"


def src() -> str:
    return CLIENT.read_text(encoding="utf-8")


class CardPass1Round15(unittest.TestCase):
    def test_party_edge_uses_cardart_dimensions(self) -> None:
        body = src()
        self.assertIn("edge.Size = UDim2.new(0, CardArt.W + 4, 0, CardArt.H + 4)", body)
        self.assertIn("slot.Position = UDim2.new(1, 0, 0, 20 + (i - 1) * (CardArt.H + 10))", body)
        self.assertIn("slot.Size = UDim2.fromOffset(CardArt.W, CardArt.H)", body)
        self.assertNotIn("HudLayout.CARD_W", body, "HudLayout old card width is no longer read here")
        self.assertNotIn("HudLayout.CARD_H", body, "HudLayout old card height is no longer read here")

    def test_edge_still_draws_and_swaps(self) -> None:
        body = src()
        self.assertEqual(body.count("CardArt.draw(inner"), 2, "grid + party edge draw paths kept")
        self.assertIn("state = PartyFn:InvokeServer(list) or state", body)
        self.assertIn("edgeTitle.Text = HudLayout.displayName(\"PARTY\")", body)
        self.assertEqual(CLIENT.read_text(encoding="utf-8"), MAP_CLIENT.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
