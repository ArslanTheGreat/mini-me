"""Map pass 20 round 12: DeepWell.state returns the live profile collection table, so callers can mutate it."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/DeepWell.luau"
MAP = ROOT / "projects/hidden-gems/Server/DeepWell.luau"
class MapPass20Round12(unittest.TestCase):
    def test_state_returns_collection_copy(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function copyCollection(src)", s)
            state = s[s.index("function DeepWell.state(player: Player)"):s.index("local function safeWhole")]
            self.assertIn("collection = copyCollection(p.collection)", state)
            self.assertNotIn("collection = p.collection", state)
