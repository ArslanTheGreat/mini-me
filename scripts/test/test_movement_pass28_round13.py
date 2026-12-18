"""FootDust.playStep floors a fractional stored pitch index (TEST ONLY). New in pass 28: after the pass 24 guard resets non-number, NaN and infinite pitch, a finite fractional pitch still produced a fractional index into pitches; the floor step makes the index valid."""

from __future__ import annotations

import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass28Round13Test(unittest.TestCase):
    def test_playstep_floors_fractional_pitch_index(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        start = d.index("local function playStep(")
        end = d.index("local function onStep(", start)
        fn = d[start:end]
        pinned = "local pitch = tonumber(state.pitch) or 1; if pitch ~= pitch or math.abs(pitch) == math.huge then pitch = 1 end; state.pitch = pitch % #pitches + 1"
        self.assertIn(pinned, fn)
        self.assertIn("state.pitch = math.floor(state.pitch)", fn)
        self.assertLess(fn.index(pinned), fn.index("state.pitch = math.floor(state.pitch)"))
        self.assertLess(fn.index("state.pitch = math.floor(state.pitch)"), fn.index("chosen.PlaybackSpeed = pitches[state.pitch]"))

        def index_of(stored, count):
            pitch = stored if isinstance(stored, (int, float)) else 1
            if pitch != pitch or abs(pitch) == math.inf:
                pitch = 1
            idx = int(pitch % count) + 1
            return idx

        self.assertEqual(3, index_of(2.5, 4))
        self.assertEqual(1, index_of(0.0, 4))
        self.assertEqual(4, index_of(3.0, 4))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootDust.luau").read_bytes(),
            (MAP / "Client/FootDust.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
