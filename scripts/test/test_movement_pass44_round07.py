"""MoveFeel.clipPitch sanitizes a non-number or non-finite sign to 0. New in pass 44: pass 25, 36 and 39 guarded the joint and Transform, not sign."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round07Test(unittest.TestCase):

    def test_clip_pitch_sanitizes_sign(self) -> None:
        s = code(SRC / "client/MoveFeel.luau")
        fn = s[s.index("local function clipPitch"):s.index("local function r6Shoulders")]
        guard = 'if type(sign) ~= "number" and type(sign) ~= "string" then sign = 0 end; sign = tonumber(sign) or 0; if sign ~= sign or math.abs(sign) == math.huge then sign = 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local z = math.atan2"))
        def clean_sign(sign):
            if not isinstance(sign, (int, float, str)) or isinstance(sign, bool):
                sign = 0
            try:
                sign = float(sign)
            except (TypeError, ValueError):
                sign = 0.0
            if sign != sign or abs(sign) == float("inf"):
                sign = 0.0
            return sign
        self.assertEqual(0.0, clean_sign("bad"))
        self.assertEqual(0.0, clean_sign(float("nan")))
        self.assertEqual(-1.0, clean_sign(-1))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveFeel.luau").read_bytes(), (MAP / "Client/MoveFeel.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
