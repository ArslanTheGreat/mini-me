"""Map pass 24 round 3: Guide.pageFloor calls tonumber on a client-supplied boolean or table page value and errors the guidebook buy handler."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass24Round3(unittest.TestCase):
    def test_page_floor_type_guard(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("local function pageFloor(value)"):s.index("-- one buy.")]
        self.assertIn('local n = if type(value) == "number" or type(value) == "string" then tonumber(value) else nil', block)
        self.assertNotIn('local n = tonumber(value)', block)
