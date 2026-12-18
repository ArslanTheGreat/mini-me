"""Map pass 24 round 11: GemkinMine.damage reads raw swing.progress and seamHealth without type checks, so a bad swing or seam pool errors the ore hit."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass24Round11(unittest.TestCase):
    def test_damage_operand_guards(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("function GemkinMine.damage(swing, seamHealth, grade)"):s.index("-- PASS 185:")]
        self.assertIn('if type(swing) ~= "table" or type(seamHealth) ~= "number" or seamHealth ~= seamHealth or seamHealth == math.huge or seamHealth == -math.huge or seamHealth <= 0 or units <= 0 then', block)
        self.assertIn('local progress = swing.progress', block)
        self.assertIn('return progress * (seamHealth / units)', block)
        self.assertNotIn('return (swing and swing.progress or 0) * (seamHealth / units)', block)
