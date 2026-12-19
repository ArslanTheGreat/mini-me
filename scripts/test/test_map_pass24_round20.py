"""Map pass 24 round 20: VillageCavern.reset calls holder:FindFirstChild and holder:SetAttribute without checking holder is an Instance, so a bad holder errors the seam reset."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
class MapPass24Round20(unittest.TestCase):
    def test_reset_holder_instance_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/VillageCavern.luau", "projects/hidden-gems-beta/src/server/VillageCavern.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            block = s[s.index("function Cavern.reset(holder: Instance): number"):s.index("function Cavern.tier(id: string): Tier?")]
            self.assertIn('if typeof(holder) ~= "Instance" then\n\t\treturn 0\n\tend', block, rel)
            self.assertLess(block.index('typeof(holder) ~= "Instance"'), block.index('holder:FindFirstChild'), rel)
