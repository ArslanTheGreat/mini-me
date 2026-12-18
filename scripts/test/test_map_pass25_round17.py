"""Map pass 25 round 17: VillageCavern.lightSeams calls GetDescendants on every parent in the list without an Instance check, so a bad holder errors the seam lamp pass."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
class MapPass25Round17(unittest.TestCase):
    def test_light_seams_parent_instance_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/VillageCavern.luau", "projects/hidden-gems-beta/src/server/VillageCavern.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            block = s[s.index("function Cavern.lightSeams(holder: Instance?): (number, number)"):s.index("local set, extras = 0, 0")]
            self.assertIn('if typeof(parent) == "Instance" then', block, rel)
            self.assertNotIn('if parent then', block, rel)
