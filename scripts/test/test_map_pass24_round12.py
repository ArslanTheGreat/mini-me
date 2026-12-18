"""Map pass 24 round 12: GemkinMine.work adds a non-number seconds value and indexes workedByOre with a nil ore, so a bad swing beat errors the endurance store."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass24Round12(unittest.TestCase):
    def test_work_operand_guards(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("function GemkinMine.work(player, ore, seconds)"):s.index("function GemkinMine.clearWork(ore)")]
        self.assertIn('if ore == nil or player == nil then\n\t\treturn 0\n\tend', block)
        self.assertIn('local dt = if type(seconds) == "number" and seconds == seconds and seconds ~= math.huge and seconds ~= -math.huge then seconds else 0', block)
        self.assertIn('local total = (inner[player] or 0) + dt', block)
        self.assertNotIn('(seconds or 0)', block)
