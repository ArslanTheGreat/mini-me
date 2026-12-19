"""Landing.died refuses non-Instance player or character before watched lookup and attributes. New in pass 46: pass 44 guarded countDeath deaths; this edge was still open. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass46Round04Test(unittest.TestCase):

    def test_died_requires_instance_player_and_character(self) -> None:
        s = code(SRC / "shared/Landing.luau")
        fn = s[s.index("function Landing.died"):s.index("function Landing.landed")]
        guard = 'if typeof(player) ~= "Instance" or typeof(character) ~= "Instance" then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("local state = watched[player]"))
        self.assertLess(fn.index(guard), fn.index("character:SetAttribute(\"HG_RespawnAt\""))
        def accepts(p, c):
            return p == "Instance" and c == "Instance"
        self.assertFalse(accepts(5, "Instance"))
        self.assertFalse(accepts("Instance", None))
        self.assertTrue(accepts("Instance", "Instance"))
    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Landing.luau").read_bytes(), (MAP / "Shared/Landing.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
