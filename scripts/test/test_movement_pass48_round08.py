"""Movement audit pass 48 round 08: FootDust.showCrater requires an Instance player.Character (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round08Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/FootDust.luau")
        fn = s[s.index("local function showCrater"):s.index("local function landed")]
        guard = 'if character and typeof(character) ~= "Instance" then character = nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local character = player.Character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index('local root = character and character:FindFirstChild("HumanoidRootPart")'))
        self.assertLess(fn.index(guard), fn.index("local thrown = throwChunks(point, normal, root)"))
        def root_for(character):
            if character and character != "Instance":
                character = None
            return None if character is None else "root"
        self.assertIsNone(root_for(5))
        self.assertEqual("root", root_for("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/FootDust.luau").read_bytes(), (MAP / "Client/FootDust.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
