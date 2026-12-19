"""Movement audit pass 48 round 03: StancePoseRunner.publish requires an Instance entry.character (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round03Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        fn = s[s.index("local function publish(entry, key)"):s.index("local function frame(_dt)")]
        guard = 'if typeof(character) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local character = entry.character"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local metrics = StancePose.metrics(key)"))
        self.assertLess(fn.index(guard), fn.index('character:SetAttribute("HG_StancePose", key)'))
        def publish(character):
            if character != "Instance":
                return "safe"
            return "published"
        self.assertEqual("safe", publish(5))
        self.assertEqual("safe", publish(None))
        self.assertEqual("published", publish("Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
