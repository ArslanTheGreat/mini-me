"""NPC pass 7 round 02: Deep Well area colour palette"""

from __future__ import annotations

import math
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass7Round02(unittest.TestCase):

    def test_deepwell_palette(self) -> None:
        for path in (H.BETA / "server" / "People.luau", H.MAP / "Server" / "People.luau"):
            code = H.code_only(H.text(path))
            for entry in ("deepwell = Color3.fromRGB(220, 174, 140)",
                          "deepwell = Color3.fromRGB(136, 92, 78)",
                          "deepwell = Color3.fromRGB(92, 100, 132)",
                          "deepwell = Color3.fromRGB(44, 48, 64)"):
                self.assertIn(entry, code, path)
        spec = r"""
local girl = People.build({ id = "miner", name = "Mica Vale", role = "girl", area = "deepwell", lines = { "Hi." } })
local hc, tc, lc = CAPTURED_DESC.HeadColor, CAPTURED_DESC.TorsoColor, CAPTURED_DESC.LeftLegColor
want(hc.R == 220 and hc.G == 174 and hc.B == 140, "deepwell skin palette")
want(tc.R == 92 and tc.G == 100 and tc.B == 132, "deepwell shirt palette")
want(lc.R == 44 and lc.G == 48 and lc.B == 64, "deepwell trouser palette")
local face = girl:FindFirstChild("Head"):FindFirstChild("Face")
local mouth = face:FindFirstChild("Mouth")
want(mouth.BackgroundColor3.R == 136 and mouth.BackgroundColor3.G == 92 and mouth.BackgroundColor3.B == 78,
  "deepwell accent palette")
local over = People.build({ id = "o", name = "O", role = "girl", area = "deepwell",
  skin = Color3.fromRGB(1, 2, 3), shirt = Color3.fromRGB(4, 5, 6), trousers = Color3.fromRGB(7, 8, 9), lines = { "Hi." } })
want(CAPTURED_DESC.HeadColor.R == 1 and CAPTURED_DESC.TorsoColor.R == 4 and CAPTURED_DESC.LeftLegColor.R == 7,
  "explicit colours still win")
local town = People.build({ id = "t", name = "T", role = "shop", lines = { "Hi." } })
want(CAPTURED_DESC.HeadColor.R == 232 and CAPTURED_DESC.TorsoColor.R == 72, "town default kept")
print("PASS NPC PASS7 R2")
"""
        code, out = H.run_luau(H.PEOPLE_SHIM, H.text(H.BETA / "server" / "People.luau"), spec, "PASS NPC PASS7 R2", "return People")
        self.assertEqual(0, code, out)
        self.assertIn("PASS NPC PASS7 R2", out)


if __name__ == "__main__":
    unittest.main()
