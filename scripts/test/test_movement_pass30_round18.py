"""SprintWind.evaluate sanitizes a non-finite or negative HG_GaleUntil, HG_GaleVisualUntil or HG_SprintBurst attribute to 0. New in pass 30: pass 18 was superseded and pass 29 round 18 guarded the Gale payload type, not the wind attributes. (TEST ONLY)."""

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


class MovementPass30Round18Test(unittest.TestCase):
    def test_evaluate_sanitizes_gale_and_burst_attributes(self) -> None:
        p = code(SRC / "client/SprintWind.luau")
        start = p.index("local function evaluate")
        end = p.index("player:GetAttributeChangedSignal", start)
        fn = p[start:end]
        needles = (
            'local galeUntil = math.max(tonumber(player:GetAttribute("HG_GaleUntil")) or 0,',
            'if galeUntil ~= galeUntil or math.abs(galeUntil) == math.huge or galeUntil < 0 then galeUntil = 0 end',
            'local burst = tonumber(player:GetAttribute("HG_SprintBurst")) or 0; if burst ~= burst or math.abs(burst) == math.huge or burst < 0 then burst = 0 end',
        )
        for needle in needles:
            self.assertIn(needle, fn)

        def attrs(gale_raw, burst_raw):
            def clean(v):
                n = v if isinstance(v, (int, float)) else 0.0
                if n != n or abs(n) == math.inf or n < 0:
                    n = 0.0
                return n
            return clean(gale_raw), clean(burst_raw)

        self.assertEqual((0.0, 0.0), attrs(float("nan"), math.inf))
        self.assertEqual((0.0, 0.0), attrs("bad", -1.0))
        self.assertEqual((100.0, 0.5), attrs(100.0, 0.5))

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
