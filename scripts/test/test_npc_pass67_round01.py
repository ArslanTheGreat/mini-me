import unittest
from npc_pass67_helpers import deepwell_src


class NpcPass67Round01(unittest.TestCase):
    def test_target1_page_open_reads_card_shop_outfitters_signals(self):
        src = deepwell_src()
        for needle in [
            "-- Pass 67 target 1: a full page hides the Deep Well prompt. Card page, shop and outfitters",
            "local function pageOpenNow(): boolean",
            'return playerGui:GetAttribute("EdgeMenu")',
            'return playerGui:GetAttribute("HG_RevealCardOpen")',
            'local bag = playerGui:FindFirstChild("FieldBag")',
            'return bag ~= nil and bag:IsA("ScreenGui") and bag.Enabled == true',
            'local cards = playerGui:FindFirstChild("GirlCards")',
            'local page = cards:FindFirstChild("Collection", true)',
            "return (screen ~= nil and screen.Visible == true) or (reveal ~= nil and reveal.Visible == true)",
        ]:
            self.assertIn(needle, src)


if __name__ == "__main__":
    unittest.main()
