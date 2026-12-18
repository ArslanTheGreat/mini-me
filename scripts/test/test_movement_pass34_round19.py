"""SprintWind.setGaleRate sanitizes a NaN, infinite or negative Count attribute to 0 before Rate. New in pass 34: pass 33 guarded follow position and pass 32 guarded the root BasePart, not a corrupted emitter Count attribute; a NaN count wrote a NaN Rate. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round19Test(unittest.TestCase):
    def test_set_gale_rate_guards_count(self) -> None:
        s = code(SRC / "client/SprintWind.luau")
        start = s.index("local function setGaleRate(on: boolean)")
        end = s.index("local function clearHost()", start)
        fn = s[start:end]
        guard = "if count ~= count or math.abs(count) == math.huge or count < 0 then count = 0 end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index('local count = tonumber(emitter:GetAttribute("Count")) or 0'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("emitter.Rate = count / span"))

        def rate(raw, span=0.5):
            count = raw if isinstance(raw, (int, float)) else 0
            if count != count or abs(count) == float("inf") or count < 0:
                count = 0
            return count / span

        self.assertEqual(0.0, rate(float("nan")))
        self.assertEqual(0.0, rate(float("inf")))
        self.assertEqual(0.0, rate(-3))
        self.assertEqual(4.0, rate(2))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/SprintWind.luau").read_bytes(),
            (MAP / "Client/SprintWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
