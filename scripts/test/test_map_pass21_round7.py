"""Map pass 21 round 7: HG_OreDamage.stageOf calls tonumber on a non-number DamageStage attribute."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DAMAGE = ROOT / "projects/hidden-gems/Server/Top/HG_OreDamage.luau"
class MapPass21Round7(unittest.TestCase):
    def test_damage_stage_type_checked(self) -> None:
        s = DAMAGE.read_text(encoding="utf-8")
        block = s[s.index("local function stageOf(trigger)"):s.index("local function watch(node)")]
        self.assertIn('local value = trigger:GetAttribute("DamageStage")', block)
        self.assertIn('if type(value) == "number" or type(value) == "string" then tonumber(value) else nil', block)
        self.assertNotIn('tonumber(trigger:GetAttribute("DamageStage"))', block)
