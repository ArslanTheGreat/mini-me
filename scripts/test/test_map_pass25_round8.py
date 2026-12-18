"""Map pass 25 round 8: GemkinMine.clearWork indexes workedByOre with a nil ore, so a nil respawn or reset errors the endurance store clear."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass25Round8(unittest.TestCase):
    def test_clear_work_nil_ore_guard(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("function GemkinMine.clearWork(ore)"):s.index("local function enduranceFactor")]
        self.assertIn('if ore == nil then\n\t\treturn\n\tend', block)
        self.assertLess(block.index('if ore == nil'), block.index('workedByOre[ore] = nil'))
