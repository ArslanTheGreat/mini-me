"""Pass 43 round 13: MoveFeel.clipPitch guards sign before multiplying the pitch. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round13Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/MoveFeel.luau')
        start = p.index('local function clipPitch(joint, sign)')
        end = p.index('local function r6Shoulders(character)', start)
        fn = p[start:end]
        self.assertIn('if type(sign) ~= "number" and type(sign) ~= "string" then sign = 1 end; local signNow = tonumber(sign) or 1; if signNow ~= signNow or math.abs(signNow) == math.huge then signNow = 1 end; return signNow * math.deg(z)', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/MoveFeel.luau').read_bytes(), (MAP / 'Client/MoveFeel.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
