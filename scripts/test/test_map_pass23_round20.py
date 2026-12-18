"""Map pass 23 round 20: Spawn sign: VillageCavern casts a present HG_Spawn to BasePart without checking its class, so a bad spawn prop errors the quest marker build."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
VC = ROOT / 'projects/hidden-gems/Server/VillageCavern.luau'
class MapPass23Round20(unittest.TestCase):
    def test_spawn_sign_basepart_guard(self) -> None:
        for rel in ("projects/hidden-gems/Server/VillageCavern.luau", "projects/hidden-gems-beta/src/server/VillageCavern.luau"):
            s = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn('local spawn = if sp and sp:IsA("BasePart") then sp else nil', s, rel)
            self.assertNotIn('(sp :: BasePart).Position.X', s, rel)
