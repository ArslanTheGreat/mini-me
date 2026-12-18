"""World pass 11 round 7: SeamFloor.start keeps an existing floor before rebuilding its folder.

Fresh fault: the early return for an existing floor ran after the old HG_SeamFloor was destroyed
and a new empty folder was made, so the seam lost its floor folder and any trim it held.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamFloor.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "SeamFloor.luau"


class T(unittest.TestCase):
    def test_existing_floor_returns_before_rebuild(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            body = s[s.index("function SeamFloor.start()"):]
            early = body.index("if existing and math.abs(existing - floorTop) <= 1.0 then")
            self.assertIn('print(string.format("[Seam] floor at y %.1f already under the seam; no extra slab needed", existing))', body, str(p))
            self.assertLess(early, body.index('workspace:FindFirstChild("HG_SeamFloor")'), str(p))
            self.assertLess(body.index('workspace:FindFirstChild("HG_SeamFloor")'), body.index('folder.Name = "HG_SeamFloor"'), str(p))
            self.assertIn('part("Seam floor"', body, str(p))
        self.assertIn("HG_Beta_PlaceInfo", M.read_text(encoding="utf-8"))
        self.assertNotIn("HG_Beta_PlaceInfo", B.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
