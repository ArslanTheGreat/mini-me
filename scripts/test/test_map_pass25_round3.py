"""Map pass 25 round 3: Guide.giveStarter reads raw Config.Gemkin.guidebook, so a missing Gemkin config errors the free first girl grant."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass25Round3(unittest.TestCase):
    def test_give_starter_guidebook_config_guard(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("function Guide.giveStarter(player)"):s.index("for _ = 1, 20 do")]
        self.assertIn('local gemkinConfig = if type(Config.Gemkin) == "table" then Config.Gemkin else {}', block)
        self.assertIn('local guidebookConfig = if type(gemkinConfig.guidebook) == "table" then gemkinConfig.guidebook else {}', block)
        self.assertIn('local id = guidebookConfig.starterId or "mica"', block)
        self.assertNotIn('local id = (Config.Gemkin.guidebook and Config.Gemkin.guidebook.starterId) or "mica"', block)
