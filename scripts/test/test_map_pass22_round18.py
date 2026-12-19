"""Map pass 22 round 18: HG_OreDamage treats Chunk and Rubble children as BaseParts without checking class."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
DMG = ROOT / 'projects/hidden-gems/Server/Top/HG_OreDamage.luau'
class MapPass22Round18(unittest.TestCase):
    def test_chunk_and_rubble_basepart_guards(self) -> None:
        s = DMG.read_text(encoding="utf-8")
        self.assertIn('if p.Name == "Rubble" and p:IsA("BasePart") then', s)
        self.assertIn('if chunk and chunk:IsA("BasePart") then', s)
        self.assertIn('if not (chunk and chunk:IsA("BasePart")) then return end', s)
        self.assertNotIn('node.Chunk.Transparency', s)
