"""Pass 43 round 06: FootIK.start guards foot.Size.Y before the sole thickness write. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round06Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/FootIK.luau')
        start = p.index('function FootIK.start(character)')
        end = p.index('function FootIK.stop(character)', start)
        fn = p[start:end]
        self.assertIn('local soleNow = foot.Size.Y; if type(soleNow) ~= "number" or soleNow ~= soleNow or math.abs(soleNow) == math.huge or soleNow <= 0 then soleNow = FootIK.SOLE * 2 end; state[leg.name .. "Sole"] = soleNow * 0.5', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/FootIK.luau').read_bytes(), (MAP / 'Client/FootIK.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
