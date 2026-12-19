"""Movement audit pass 26 round 14: Parkour.clear tolerates a missing or non-table cooldown table (TEST ONLY).

New in pass 26: clear now rebuilds state.cooldown when it is missing or not a table before the
cooldown wipe, so a corrupted state does not error on respawn and still resets every timer.
Pass 19 round 01 and pass 25 round 19 reset the values in a valid table; table presence was open.
"""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass26Round14Test(unittest.TestCase):
    def test_clear_rebuilds_missing_cooldown_table(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.clear")
        end = p.index("local function unit", start)
        fn = p[start:end]
        guard = 'if type(state.cooldown) ~= "table" then\n\t\tstate.cooldown = {}\n\tend'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("for _, key in ipairs(COOLDOWNS) do"))

        def clear(state):
            state = dict(state)
            if not isinstance(state.get("cooldown"), dict):
                state["cooldown"] = {}
            for key in ("dash", "roll", "vault", "wallrun", "slide"):
                state["cooldown"][key] = 0
            return state

        out = clear({"mode": "dash", "cooldown": None})
        self.assertEqual(0, out["cooldown"]["dash"])
        out2 = clear({"mode": "dash"})
        self.assertEqual(set(out2["cooldown"]), {"dash", "roll", "vault", "wallrun", "slide"})

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "shared" / "Parkour.luau").read_bytes(),
            (MAP / "Shared" / "Parkour.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
