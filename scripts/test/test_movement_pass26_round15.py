"""Movement audit pass 26 round 15: PlayerMoves.writeStamina rejects non-finite stamina value and seconds (TEST ONLY).

New in pass 26: the stamina publisher now sanitizes a corrupted non-number, NaN or infinite
stamina value and seconds reading before rounding HG_Stamina and HG_StaminaSeconds, so the bar
and its proof attributes stay in 0..1 and finite. Pass 20 round 07 guarded writeParkour only.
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


class MovementPass26Round15Test(unittest.TestCase):
    def test_write_stamina_sanitizes_value_and_seconds(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        start = m.index("local function writeStamina()")
        end = m.index("local function writeAttributes", start)
        fn = m[start:end]
        self.assertIn("local raw = tonumber(stamina.value) or 0; if raw ~= raw or math.abs(raw) == math.huge then raw = 0 end", fn)
        self.assertIn("raw = math.clamp(raw, 0, 1)", fn)
        self.assertIn("local secRaw = tonumber(SprintStamina.seconds(stamina)) or 0; if secRaw ~= secRaw or math.abs(secRaw) == math.huge then secRaw = 0 end", fn)
        self.assertLess(fn.index("local raw ="), fn.index("local value = math.floor(raw * 1000"))
        self.assertLess(fn.index("local secRaw ="), fn.index("local seconds = math.floor(secRaw * 10"))

        def write(value):
            raw = value if isinstance(value, (int, float)) else 0.0
            if raw != raw or abs(raw) == math.inf:
                raw = 0.0
            raw = max(0.0, min(1.0, raw))
            bar = math.floor(raw * 1000 + 0.5) / 1000
            seconds = math.floor((raw * 8.0) * 10 + 0.5) / 10
            return bar, seconds

        self.assertEqual((0.0, 0.0), write(float("nan")))
        self.assertEqual((0.0, 0.0), write(math.inf))
        self.assertEqual((1.0, 8.0), write(1.0))
        self.assertEqual((0.5, 4.0), write(0.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "PlayerMoves.luau").read_bytes(),
            (MAP / "Client" / "PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
