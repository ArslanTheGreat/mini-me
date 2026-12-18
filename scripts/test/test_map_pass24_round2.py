"""Map pass 24 round 2: Guide.ownedOf loops p.inventory without checking the profile or inventory table, so a corrupt profile errors the guide state."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass24Round2(unittest.TestCase):
    def test_owned_of_profile_inventory_guard(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("local function ownedOf(p)"):s.index("local function chips()")]
        self.assertIn('local seen = {}\n\tif type(p) ~= "table" then\n\t\treturn seen\n\tend', block)
        self.assertIn('local inventory = if type(p.inventory) == "table" then p.inventory else {}', block)
        self.assertIn('for key in inventory do', block)
        self.assertNotIn('for key in p.inventory or {} do', block)
