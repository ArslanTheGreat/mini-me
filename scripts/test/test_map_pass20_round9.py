"""Map pass 20 round 9: BETA DeepWellClient does not guard incomplete DeepWellRemotes."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/DeepWellClient.luau"
MAP = ROOT / "projects/hidden-gems/Client/DeepWellClient.luau"
class MapPass20Round9(unittest.TestCase):
    def test_incomplete_remotes_guard_on_both(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("if not (getState and pullRemote and openRemote) then", s)
            self.assertIn('return "DeepWellClient: remotes incomplete"', s)
