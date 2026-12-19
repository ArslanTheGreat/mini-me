"""NPC pass 11 round 08: TownFolk path sampling rejects huge and non-finite lengths."""

from __future__ import annotations

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from scripts.test import npc_v794_helpers as H


class NpcPass11Round08(unittest.TestCase):

    def test_path_sample_cap(self) -> None:
        for path in (H.BETA / "server" / "TownFolk.luau", H.MAP / "Server" / "TownFolk.luau"):
            code = H.code_only(H.text(path))
            self.assertIn("local MAX_PATH_SAMPLES = 512", code, path)
            samples = code[code.index("local function pathSamples"):code.index("local function pathClear")]
            clear = code[code.index("local function pathClear"):code.index("local started = false")]
            for block in (samples, clear):
                self.assertIn("if not finite(length) then", block, path)
                self.assertIn("if samples ~= samples or samples == math.huge or samples > MAX_PATH_SAMPLES then", block, path)
                self.assertIn("samples = math.max(1, samples)", block, path)
            self.assertIn("return out", samples, path)
            self.assertIn("return false", clear, path)


if __name__ == "__main__":
    unittest.main()
