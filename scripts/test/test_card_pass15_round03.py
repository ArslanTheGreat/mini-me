"""Pass 15 round 3: the card face title bar gets a bright stone inner lip for a richer bevel."""

from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "CardArt.luau"
MAP_ART = ROOT / "projects" / "hidden-gems" / "Shared" / "CardArt.luau"


class CardPass15Round03(unittest.TestCase):
    def test_title_lip(self) -> None:
        body = ART.read_text(encoding="utf-8")
        clean = (
            '\tlocal titleLip = frame(root, "Title lip", UDim2.fromOffset(8, 7), UDim2.fromOffset(80, 1), Color3.fromRGB(186, 176, 158))\n'
            '\ttitleLip.BackgroundTransparency = 0.45\n'
            '\ttitleLip.ZIndex = 2'
        )
        self.assertIn(clean, body)
        self.assertLess(body.index('titleCap.ZIndex = 2'), body.index(clean))
        self.assertLess(body.index(clean), body.index('-- 2. the art window'))
        self.assertEqual(body.count('"Title lip"'), 1)
        self.assertEqual(ART.read_text(encoding="utf-8"), MAP_ART.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
