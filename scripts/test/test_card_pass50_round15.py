"""Pass 50 round 15: companion name rarity rank and colours update live."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass50_pin import ART, MAP_ART, ROSTER, CLIENT, MAP_CLIENT, COMP, MAP_COMP, SERVER, MAP_SERVER, read, mirror, between, offsets, card_height


class T(unittest.TestCase):
    def test_companion_live_fields(self) -> None:
        src = read(COMP)
        mirror(self, COMP, MAP_COMP)
        block = between(src, "local function refreshCardArt()", "local function overlayOpen()")
        for token in ("tostring(girl.name or \"\")", "tostring(girl.rarity or \"\")", "tostring(girl.familyColour)", "tostring(girl.clothColour)", "tostring(girl.trimColour)", "tostring(girl.skinColour)", "tostring(girl.hairColour)", "tostring(girl.eyeColour)", "tostring(CardArt.artId(girl))", "tostring(girl.revealed or false)"):
            self.assertIn(token, block, token)
        self.assertIn("local rosterRow = CardArt.byId[girl.id]", block)
        self.assertIn("girl = CardArt.liveRow(girl, rosterRow)", block)
        self.assertLess(block.index("girl = CardArt.liveRow(girl, rosterRow)"), block.index("local sig ="))


if __name__ == "__main__":
    unittest.main(verbosity=2)
