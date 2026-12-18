"""Map pass 25 round 13: OreRevamp.respawn writes fields on a non-table state and calls SetAttribute on a non-Instance node, so a bad respawn errors the node timer."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass25Round13(unittest.TestCase):
    def test_respawn_state_and_node_guards(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function respawn(s)"):s.index("-- PASS 186: freeing a core")]
        self.assertIn('if type(s) ~= "table" or typeof(s.m) ~= "Instance" then\n\t\treturn\n\tend', block)
        self.assertIn('if type(s.visible) == "function" then s.visible(true) end', block)
        self.assertLess(block.index('typeof(s.m) ~= "Instance"'), block.index('s.seams = 0'))
