"""FootIK.step sanitizes a corrupted stored per-leg Weight before the planted check and fade compare (TEST ONLY). New in pass 29: pass 27 round 12 guarded planted's argument and pass 26 round 07 guarded the stored sole, not the stored weight. (TEST ONLY)."""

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


class MovementPass29Round19Test(unittest.TestCase):
    def test_step_sanitizes_stored_weight(self) -> None:
        s = code(SRC / "client" / "FootIK.luau")
        start = s.index("function FootIK.step")
        end = s.index("function FootIK.start", start)
        fn = s[start:end]
        guard = 'local weightNow = tonumber(state[leg.name .. "Weight"]) or 0; if weightNow ~= weightNow or math.abs(weightNow) == math.huge then weightNow = 0 end; state[leg.name .. "Weight"] = weightNow'
        self.assertIn(guard, fn)

        def clean(raw):
            w = raw if isinstance(raw, (int, float)) else 0.0
            if w != w or abs(w) == math.inf:
                w = 0.0
            return w

        self.assertEqual(0.0, clean("bad"))
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(0.0, clean(math.inf))
        self.assertEqual(0.5, clean(0.5))
        self.assertEqual(1.0, clean(1.0))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/FootIK.luau").read_bytes(),
            (MAP / "Client/FootIK.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
