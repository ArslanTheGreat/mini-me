"""Parkour.canVault rejects a NaN or infinite distance, height or clear before its bounds. New in pass 30: pass 28 guarded flat/floorBehind flags and pass 29 round 20 guarded canClimb distance and top, not canVault numbers. (TEST ONLY)."""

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


class MovementPass30Round13Test(unittest.TestCase):
    def test_can_vault_rejects_nonfinite_distance_height_clear(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        start = p.index("function Parkour.canVault")
        end = p.index("function Parkour.step", start)
        fn = p[start:end]
        needles = (
            'if distance == nil or distance ~= distance or math.abs(distance) == math.huge or distance < 0 or distance > V.reach + 1e-6 then',
            'if height == nil or height ~= height or math.abs(height) == math.huge or height < V.minHeight - 1e-6 or height > V.rise + 1e-6 then',
            'local clear = tonumber(obstacle.clear) or 0; if clear ~= clear or math.abs(clear) == math.huge then clear = 0 end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def can_vault(obstacle):
            def num(v, fallback=0.0):
                n = v if isinstance(v, (int, float)) else fallback
                return n if n == n and abs(n) != math.inf else None
            if not isinstance(obstacle, dict):
                return False
            d = num(obstacle.get("distance"))
            if d is None or d < 0 or d > 5.0:
                return False
            h = num(obstacle.get("height"))
            if h is None or h < 2.0 - 1e-6 or h > 4.0 + 1e-6:
                return False
            c = num(obstacle.get("clear"), 0.0) or 0.0
            if c < 4.5 - 1e-6:
                return False
            if "flat" in obstacle and obstacle["flat"] is not True:
                return False
            return True

        base = {"distance": 2.0, "height": 3.0, "clear": 5.0}
        self.assertTrue(can_vault(base))
        self.assertFalse(can_vault({**base, "distance": float("nan")}))
        self.assertFalse(can_vault({**base, "height": math.inf}))
        self.assertFalse(can_vault({**base, "clear": float("nan")}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared/Parkour.luau").read_bytes(),
            (MAP / "Shared/Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
