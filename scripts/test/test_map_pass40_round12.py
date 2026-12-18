"""Map audit pass 40 round 12: Chibi.build defaults bad skin and cloth colours."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects/hidden-gems-beta/src/shared/Chibi.luau"
M = ROOT / "projects/hidden-gems/Shared/Chibi.luau"


class MapPass40Round12(unittest.TestCase):
    def test_guard(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index('function Chibi.build(parent, girl, cf, scale, anchored)'):s.index('local bodyTop = 1.04 * s', s.index('function Chibi.build(parent, girl, cf, scale, anchored)'))]
            self.assertIn('if typeof(skin) ~= "Color3" then\n\t\tskin = Color3.fromRGB(232, 196, 168)\n\tend\n\tlocal cloth = girl.clothColour or girl.cloth\n\tif typeof(cloth) ~= "Color3" then\n\t\tcloth = Color3.fromRGB(186, 146, 84)\n\tend', block, str(p))
            self.assertLess(block.index('if typeof(skin) ~= "Color3" then\n\t\tskin = Color3.fromRGB(232, 196, 168)\n\tend\n\tlocal cloth = girl.clothColour or girl.cloth\n\tif typeof(cloth) ~= "Color3" then\n\t\tcloth = Color3.fromRGB(186, 146, 84)\n\tend'), block.index('local headSize = Chibi.HEAD * s'), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"), "BETA/map copies differ")


if __name__ == "__main__":
    unittest.main()
