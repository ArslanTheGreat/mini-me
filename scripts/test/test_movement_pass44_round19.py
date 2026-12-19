"""PlayerMoves.writeStamina replaces a non-table stamina state before indexing it. New in pass 44: pass 38 round 10 guarded the value field inside a table only."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass44Round19Test(unittest.TestCase):

    def test_write_stamina_replaces_non_table_state(self) -> None:
        s = code(SRC / "client/PlayerMoves.luau")
        fn = s[s.index("local function writeStamina()"):s.index("local function writeAttributes")]
        guard = 'if type(stamina) ~= "table" then stamina = { value = 0, exhausted = true, sprinting = false } end'
        old = 'if type(stamina) == "table" and type(stamina.value) ~= "number" and type(stamina.value) ~= "string" then stamina.value = 0 end'
        self.assertIn(guard, fn)
        self.assertIn(old, fn)
        self.assertLess(fn.index(guard), fn.index(old))
        def norm(state):
            if not isinstance(state, dict):
                state = {"value": 0, "exhausted": True, "sprinting": False}
            return state
        self.assertEqual(0, norm(5)["value"])
        self.assertTrue(norm(None)["exhausted"])
        self.assertEqual(0.5, norm({"value": 0.5})["value"])

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
