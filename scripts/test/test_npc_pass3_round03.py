"""NPC pass 3 round 03: Deep Well girl looks vary by skin and build"""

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


class NpcPass3Round03(unittest.TestCase):
    def test_girl_traits_vary(self) -> None:
        for path in (H.BETA / "server" / "DeepWell.luau", H.MAP / "Server" / "DeepWell.luau"):
            src = H.text(path)
            traits = src[src.index("local GIRL_TRAITS = {"):src.index("local function buildGirl")]
            skins = re.findall(r'(\w+) = \{[^{}]*skin = Color3\.fromRGB\((\d+), (\d+), (\d+)\)', traits)
            self.assertEqual({"miner", "fighter"}, {name for name, *_ in skins}, path)
            self.assertNotEqual(skins[0][1:], skins[1][1:], "girls need different skin tones")
            heights = [float(v) for v in re.findall(r"height = ([0-9.]+)", traits)]
            widths = [float(v) for v in re.findall(r"width = ([0-9.]+)", traits)]
            self.assertEqual(2, len(heights), path)
            self.assertEqual(2, len(widths), path)
            self.assertTrue(all(0.9 <= v <= 1.15 for v in heights + widths), path)
            self.assertNotEqual(heights[0], heights[1], path)
            build = src[src.index("local function buildGirl"):src.index("DeepWell.girls = {}")]
            self.assertIn("local trait = GIRL_TRAITS[girl.id] or {}", build, path)
            self.assertIn("skin = trait.skin or Color3.fromRGB(232, 196, 168)", build, path)
            self.assertIn("height = trait.height or", build, path)
            self.assertIn("width = trait.width or 0.94", build, path)
        self.assertEqual(H.text(H.BETA / "server" / "DeepWell.luau"), H.text(H.MAP / "Server" / "DeepWell.luau"))


if __name__ == "__main__":
    unittest.main()
