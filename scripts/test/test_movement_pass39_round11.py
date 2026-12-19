"""FootDust.step sanitizes a non-finite root height in the air branch before tracking airPeak. New in pass 39: pass 28 guarded stored airPeak, not a non-finite live root.Position.Y read into the peak. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round11Test(unittest.TestCase):

    def test_step_sanitizes_root_height_in_air(self) -> None:
        s = code(SRC / "client/FootDust.luau")
        fn = s[s.index("local function step(dt: number)"):s.index("local running = false")]
        guard = 'local rootY = root.Position.Y; if rootY ~= rootY or math.abs(rootY) == math.huge then rootY = state.airPeak or 0 end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("if air then"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("state.airPeak = math.max(state.airPeak or rootY, rootY)"))
        def root_y(value, peak):
            y = value if isinstance(value, (int, float)) else 0.0
            if y != y or abs(y) == float("inf"):
                y = peak if isinstance(peak, (int, float)) else 0.0
            return y
        self.assertEqual(12.0, root_y(12.0, None))
        self.assertEqual(9.0, root_y(float("nan"), 9.0))
        self.assertEqual(0.0, root_y(float("inf"), None))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
