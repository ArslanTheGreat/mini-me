"""Map pass 20 round 7: GuidePanel trusts a fractional/NaN/unknown HG_OpenGuide floor."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/GuidePanel.luau"
MAP = ROOT / "projects/hidden-gems/Client/GuidePanel.luau"
class MapPass20Round7(unittest.TestCase):
    def test_valid_floor_helper_used_everywhere(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function validFloor(value): number?", s)
            self.assertIn("if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) then", s)
            self.assertIn("if Guidebook.floors[n] == nil then", s)
            open_block = s[s.index("openPanel = function(floor)"):s.index("local function syncEdge()")]
            self.assertIn("local wanted = validFloor(floor)", open_block)
            self.assertIn("if wanted then", open_block)
            attr = s[s.index('GetAttributeChangedSignal("HG_OpenGuide")'):]
            self.assertIn("local wanted = validFloor(open)", attr)
            self.assertIn("openPanel(wanted)", attr)
            self.assertNotIn("openPanel(open)", attr)
