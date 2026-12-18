"""Map pass 20 round 10: DeepWellClient retryRefresh must require a table reply and stay bounded."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/client/DeepWellClient.luau"
MAP = ROOT / "projects/hidden-gems/Client/DeepWellClient.luau"
class MapPass20Round10(unittest.TestCase):
    def test_retry_refresh_table_and_cap(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            helper = s[s.index("local function retryRefresh()"):s.index("pull1.Activated:Connect")]
            self.assertIn('if ok and type(fresh) == "table" then', helper)
            self.assertIn("if attempt < 10 then", helper)
            self.assertLess(helper.index('if ok and type(fresh) == "table" then'), helper.index("applyState(fresh)"))
