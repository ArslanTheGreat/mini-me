"""PlayerMoves.writeAttributes sanitizes a non-finite speed before publishing and writing WalkSpeed. New in pass 39: pass 34 guarded stepSprint Health and pass 20 guarded writeParkour, not this speed operand. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round18Test(unittest.TestCase):

    def test_write_attributes_sanitizes_speed(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function writeAttributes(hum, speed)"):s.index("local function probeClimbWall")]
        guard = 'speed = tonumber(speed) or 0; if speed ~= speed or math.abs(speed) == math.huge or speed < 0 then speed = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("writeStamina()"))
        self.assertLess(fn.index(guard), fn.index('player:SetAttribute("HG_MoveWalkSpeed", speed)'))
        def clean(v):
            x = float(v) if isinstance(v, (int, float, str)) and not isinstance(v, bool) else 0.0
            if x != x or abs(x) == float("inf") or x < 0:
                x = 0.0
            return x
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(0.0, clean(-5))
        self.assertEqual(18.0, clean("18"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
