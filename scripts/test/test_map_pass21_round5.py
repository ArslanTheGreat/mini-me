"""Map pass 21 round 5: OreRevamp.respawnSeconds calls tonumber on a non-number RespawnSeconds attribute."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / "projects/hidden-gems/Server/Top/OreRevamp.luau"
class MapPass21Round5(unittest.TestCase):
    def test_respawn_attribute_safe(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function respawnSeconds(m)"):s.index("local function gradeNumber(letter)")]
        self.assertIn('local n = numberAttr(m and m:GetAttribute("RespawnSeconds")) or 60', block)
        self.assertNotIn("tonumber(m and m:GetAttribute", block)
