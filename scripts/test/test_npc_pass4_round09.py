"""NPC pass 4 round 09: record sampled walker trail points"""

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


class NpcPass4Round09(unittest.TestCase):
    def test_path_samples_reserved(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local function pathSamples", code, path)
            helper = code[code.index("local function pathSamples"):code.index("local function pathClear")]
            self.assertIn("local step = 4", helper, path)
            self.assertIn("math.ceil(length / step)", helper, path)
            self.assertIn("for s = 1, samples - 1 do", helper, path)
            self.assertIn("Vector3.new(a.X + dx * t, a.Y, a.Z + dz * t)", helper, path)
            self.assertIn("for _, wp in ipairs(pathSamples(loopPath)) do", code, path)
            self.assertIn("table.insert(occupied, { x = wp.X, z = wp.Z })", code, path)


if __name__ == "__main__":
    unittest.main()
