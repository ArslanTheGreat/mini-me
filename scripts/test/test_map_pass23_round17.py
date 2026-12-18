"""Map pass 23 round 17: OreBreak.cut and bodyOf call node:FindFirstChild without checking the node is an Instance."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BRK = ROOT / 'projects/hidden-gems/Server/Top/OreBreak.luau'
class MapPass23Round17(unittest.TestCase):
    def test_break_node_instance_guard(self) -> None:
        s = BRK.read_text(encoding="utf-8")
        self.assertIn('local function bodyOf(node)\n\tif typeof(node) ~= "Instance" then\n\t\treturn nil\n\tend', s)
        self.assertIn('function OreBreak.cut(node)\n\tif typeof(node) ~= "Instance" then\n\t\treturn nil\n\tend', s)
