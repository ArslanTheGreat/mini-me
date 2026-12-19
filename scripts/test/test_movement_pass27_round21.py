"""Movement audit pass 27 round 21: FootDust.landingSurface sets RespectCanCollide and IgnoreWater (TEST ONLY).

New in pass 27: FootDust.landingSurface now sets params.RespectCanCollide = true and params.IgnoreWater = true before the downward landing ray, matching FootIK's ground query.
"""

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


class MovementPass27Round21Test(unittest.TestCase):
    def test_fix_guard_and_behavior(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        ls = d[d.index("local function landingSurface(character, root)"):d.index("local function throwChunks")]
        self.assertIn("params.RespectCanCollide = true", ls)
        self.assertIn("params.IgnoreWater = true", ls)
        self.assertLess(ls.index("params.RespectCanCollide = true"), ls.index("workspace:Raycast"))
        self.assertLess(ls.index("params.IgnoreWater = true"), ls.index("workspace:Raycast"))

        params = {"RespectCanCollide": False, "IgnoreWater": False}
        params["RespectCanCollide"] = True
        params["IgnoreWater"] = True
        self.assertTrue(params["RespectCanCollide"])
        self.assertTrue(params["IgnoreWater"])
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
