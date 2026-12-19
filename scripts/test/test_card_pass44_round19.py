"""Pass 44 round 19: push cleans a broken party table before table.concat writes attributes."""
from __future__ import annotations
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_pass44_pin import SERVER, MAP_SERVER, read, mirror


class T(unittest.TestCase):
    def test_push_clean_party(self) -> None:
        src = read(SERVER)
        mirror(self, SERVER, MAP_SERVER)
        block = src[src.index("local function push(player)"):src.index("function Cards.state(player)")]
        for token in (
            "local cleanParty = {}",
            'for _, id in ipairs(s.party) do\n\t\tif type(id) == "string" and id ~= "" then\n\t\t\ttable.insert(cleanParty, id)\n\t\tend\n\tend',
            "if #cleanParty == 0 then\n\t\tcleanParty = { STARTER }\n\tend",
            "s.party = cleanParty",
        ):
            self.assertIn(token, block, token)
        self.assertLess(block.index('if type(s.mode) ~= "table" then s.mode = {} end'), block.index("local cleanParty = {}"))
        self.assertLess(block.index("s.party = cleanParty"), block.index("local function setAttr(name, value)"))
        self.assertLess(block.index("s.party = cleanParty"), block.index('setAttr("Cards_party"'))


if __name__ == "__main__":
    unittest.main(verbosity=2)
