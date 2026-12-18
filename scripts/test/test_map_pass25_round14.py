"""Map pass 25 round 14: OreBreak.clear indexes active with a nil node and calls Destroy on a corrupted group, so a bad clear errors the slab cleanup."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BRK = ROOT / 'projects/hidden-gems/Server/Top/OreBreak.luau'
class MapPass25Round14(unittest.TestCase):
    def test_clear_node_and_group_guards(self) -> None:
        s = BRK.read_text(encoding="utf-8")
        block = s[s.index("function OreBreak.clear(node)"):s.index("return OreBreak")]
        self.assertIn('if node == nil then\n\t\treturn\n\tend', block)
        self.assertIn('if typeof(group) == "Instance" and group.Parent then', block)
        self.assertNotIn('if group and group.Parent then', block)
