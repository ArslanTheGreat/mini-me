"""Pass 43 round 15: MoveStride.publish normalizes a non-boolean active flag. New in pass 43: not covered by passes 1-42. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass43Round15Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/MoveStride.luau')
        start = p.index('local function publish(character')
        end = p.index('local function restore(entry', start)
        fn = p[start:end]
        self.assertIn('if type(active) ~= "boolean" then active = false end', fn)
        self.assertIn('character:SetAttribute("HG_StrideActive", active)', fn)

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/MoveStride.luau').read_bytes(), (MAP / 'Client/MoveStride.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
