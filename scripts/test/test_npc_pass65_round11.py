import unittest
from npc_pass65_helpers import guidancehud


class NpcPass65Round11(unittest.TestCase):
    def test_card_page_open_helper_checks_edge_menu_and_reveal_overlay(self):
        src = guidancehud()
        for needle in [
            "-- Pass 65 target 3: the card page is the card binder or a card reveal overlay.",
            "local function cardPageOpen(): boolean",
            'local edge = playerGui:GetAttribute("EdgeMenu")',
            'if type(edge) == "string" and edge ~= "" then return true end',
            'return playerGui:GetAttribute("HG_RevealCardOpen") == true',
            "local function hintsBlockedNow(): boolean",
            "return guideHidden or cardPageOpen()",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
