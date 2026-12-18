"""Locomotion._play normalizes a non-string name to idle before publishing. New in pass 44: no earlier active pass guarded _play name type."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round18Test(unittest.TestCase):

    def test_play_normalizes_non_string_name(self) -> None:
        s = code(SRC / "client/Locomotion.luau")
        fn = s[s.index("local function _play"):s.index("local function pick")]
        guard = 'if type(name) ~= "string" then name = "idle" end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('player:SetAttribute("HG_MoveWanted", name)'))
        def norm(name):
            if not isinstance(name, str):
                name = "idle"
            return name
        self.assertEqual("idle", norm(5))
        self.assertEqual("idle", norm(None))
        self.assertEqual("walk", norm("walk"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/Locomotion.luau").read_bytes(), (MAP / "Client/Locomotion.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
