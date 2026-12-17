"""World pass 5 round 8: BETA seam face, shard and crack parts must not answer queries or touches like the map."""
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "VillageCavern.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "VillageCavern.luau"
class T(unittest.TestCase):
    def test_seam_non_query_non_touch(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for name in ("face", "shardPart", "crack"):
                for prop in ("CanQuery", "CanTouch"):
                    self.assertIn(f"{name}.{prop} = false", s, f"{p} {name}.{prop}")
            a = s.index('local face = part(model, "Cut face"')
            b = s.index("model:SetAttribute(\"FaceTint\"", a)
            block = s[a:b]
            for needle in ("face.CanQuery = false", "face.CanTouch = false", "shardPart.CanQuery = false", "shardPart.CanTouch = false", "crack.CanQuery = false", "crack.CanTouch = false"):
                self.assertIn(needle, block, str(p))
if __name__ == "__main__": unittest.main()
