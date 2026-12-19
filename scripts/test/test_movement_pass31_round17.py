"""FootDust.showCrater sanitizes a non-vector, string, NaN or infinite foot point before the offset maths. New in pass 31: pass 26 round 16 guarded position and normal and pass 30 round 16 guarded fallHeight, not the optional foot argument; a bad foot errored or wrote non-finite offset attributes. (TEST ONLY)."""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass31Round17Test(unittest.TestCase):
    def test_show_crater_sanitizes_foot_point(self) -> None:
        d = code(SRC / "client/FootDust.luau")
        start = d.index("local function showCrater")
        end = d.index("local function landed", start)
        fn = d[start:end]
        needles = (
            "local fvx, fvy, fvz = 0, 0, 0",
            'if type(foot) == "userdata" or type(foot) == "table" then',
            "fvx, fvy, fvz = tonumber(foot.X) or 0, tonumber(foot.Y) or 0, tonumber(foot.Z) or 0; if fvx ~= fvx or math.abs(fvx) == math.huge then fvx = 0 end; if fvy ~= fvy or math.abs(fvy) == math.huge then fvy = 0 end; if fvz ~= fvz or math.abs(fvz) == math.huge then fvz = 0 end",
            "local offset = point - Vector3.new(fvx, fvy, fvz)",
        )
        for needle in needles:
            self.assertIn(needle, fn)
        self.assertLess(fn.index("local fvx, fvy, fvz = 0, 0, 0"), fn.index("local offset = point - Vector3.new(fvx, fvy, fvz)"))

        def foot_xyz(foot):
            vx = vy = vz = 0
            if foot is not None and isinstance(foot, (list, tuple, dict)):
                if isinstance(foot, dict):
                    vals = (foot.get("X"), foot.get("Y"), foot.get("Z"))
                else:
                    vals = foot
                out = []
                for v in vals:
                    n = v if isinstance(v, (int, float)) else 0
                    if n != n or abs(n) == math.inf:
                        n = 0
                    out.append(n)
                vx, vy, vz = out
            return vx, vy, vz

        self.assertEqual((0, 0, 0), foot_xyz("bad"))
        self.assertEqual((0, 0, 0), foot_xyz({"X": float("nan"), "Y": math.inf, "Z": "x"}))
        self.assertEqual((1, 2, 3), foot_xyz({"X": 1, "Y": 2, "Z": 3}))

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
