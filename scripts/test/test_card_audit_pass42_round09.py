"""Card audit pass 42 round 09: floating card trail rejects NaN or infinite CFrames and offsets 1-3 stay safe."""
from __future__ import annotations
import math, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from card_audit_pass42_pin import COMP, read, offsets, projected_rect, overlap


class T(unittest.TestCase):
    def test_finite_cframe_guard_and_offsets(self) -> None:
        src = read(COMP)
        self.assertIn("local function finiteCFrame(value, fallback)", src)
        block = src[src.index("local function finiteCFrame(value, fallback)"):src.index("local OFFSETS = {")]
        for token in (
            'if typeof(value) ~= "CFrame" then',
            "local p = value.Position",
            "local finiteX = p.X == p.X and p.X ~= math.huge and p.X ~= -math.huge",
            "local finiteY = p.Y == p.Y and p.Y ~= math.huge and p.Y ~= -math.huge",
            "local finiteZ = p.Z == p.Z and p.Z ~= math.huge and p.Z ~= -math.huge",
            "if not finiteX or not finiteY or not finiteZ then",
            "return fallback",
        ):
            self.assertIn(token, block, token)
        self.assertIn("target = finiteCFrame(target, r.CFrame * offsetFor(1))", src)
        self.assertIn("now = finiteCFrame(now, target)", src)
        self.assertIn("local target = r.CFrame * offsetFor(i)", src)
        rows = offsets(src)
        for count in (1, 2, 3):
            for view_w, view_h in ((1280, 720), (1920, 863), (1920, 1080)):
                rects = [projected_rect(rows[i], view_w, view_h, 20.0, 4.048) for i in range(count)]
                for i in range(count):
                    self.assertGreaterEqual(rects[i][0], 12.0)
                    self.assertLessEqual(rects[i][2], view_w - 12.0)
                    for j in range(i + 1, count):
                        self.assertFalse(overlap(rects[i], rects[j], gap=4.0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
