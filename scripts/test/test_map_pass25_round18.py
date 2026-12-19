"""Map pass 25 round 18: VillageCavern.open_pocket calls holder:FindFirstChild and concatenates tierId without type checks, so a bad holder or tier id errors the pocket open."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
class MapPass25Round18(unittest.TestCase):
    def test_open_pocket_holder_and_tier_guards(self) -> None:
        for rel in ("projects/hidden-gems/Server/VillageCavern.luau", "projects/hidden-gems-beta/src/server/VillageCavern.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            block = s[s.index("function Cavern.open_pocket(holder: Instance, tierId: string): boolean"):s.index("local function setSpent")]
            self.assertIn('if typeof(holder) ~= "Instance" or type(tierId) ~= "string" then\n\t\treturn false\n\tend', block, rel)
            self.assertLess(block.index('typeof(holder) ~= "Instance"'), block.index('holder:FindFirstChild'), block)
