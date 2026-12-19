"""Map pass 20 round 14: SeamWalk trusts non-finite body or step values into NaN movement."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/SeamWalk.luau"
MAP = ROOT / "projects/hidden-gems/Server/SeamWalk.luau"
class MapPass20Round14(unittest.TestCase):
    def test_finite_guards_in_clearance_next_and_pullout(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function finite(v)", s)
            clear = s[s.index("function SeamWalk.clearance"):s.index("function SeamWalk.next")]
            self.assertIn("if not finite(x) or not finite(z) then", clear)
            nxt = s[s.index("function SeamWalk.next"):s.index("function SeamWalk.pullOut")]
            self.assertIn("if not finite(px) or not finite(pz) then", nxt)
            self.assertIn('return 0, 0, "hold", 0', nxt)
            self.assertIn("if not finite(wx) or not finite(wz) or not finite(hx) or not finite(hz) or not finite(range) or range <= 0 then", nxt)
            pull = s[s.index("function SeamWalk.pullOut"):]
            self.assertIn("if not finite(x) or not finite(z) or not finite(hx) or not finite(hz) or not finite(range) or range <= 0 then", pull)
