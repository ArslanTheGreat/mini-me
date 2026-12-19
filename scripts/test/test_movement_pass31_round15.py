"""PlayerMoves.writeParkour sanitizes non-finite stance height, speed, stamina scale, climb top and vault values. New in pass 31: pass 29 round 14 guarded probeClimbWall geometry, not the plan numbers this writer publishes; a NaN plan value passed every compare and reached the attributes. (TEST ONLY)."""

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


class MovementPass31Round15Test(unittest.TestCase):
    def test_write_parkour_sanitizes_plan_numbers(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        start = m.index("local function writeParkour")
        end = m.index("local function stepSprint", start)
        block = m[start:end]
        needles = (
            "local height = tonumber(plan.stanceHeight) or 0; if height ~= height or math.abs(height) == math.huge then height = 0 end",
            "local speed = tonumber(plan.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end",
            "local staminaScale = tonumber(plan.stamina) or 0; if staminaScale ~= staminaScale or math.abs(staminaScale) == math.huge then staminaScale = 0 end",
            "local top = tonumber(plan.climbTop) or 0; if top ~= top or math.abs(top) == math.huge then top = 0 end",
            "local vaultHeight = if vaulting then (tonumber(plan.vaultHeight) or 0) else 0; if vaultHeight ~= vaultHeight or math.abs(vaultHeight) == math.huge then vaultHeight = 0 end",
            "local vaultSpeed = if vaulting then (tonumber(plan.speed) or 0) else 0; if vaultSpeed ~= vaultSpeed or math.abs(vaultSpeed) == math.huge then vaultSpeed = 0 end",
        )
        for needle in needles:
            self.assertIn(needle, block)

        def safe(v):
            n = v if isinstance(v, (int, float)) else 0
            if n != n or abs(n) == math.inf:
                n = 0
            return n

        self.assertEqual(0, safe(float("nan")))
        self.assertEqual(0, safe(math.inf))
        self.assertEqual(3.2, safe(3.2))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
