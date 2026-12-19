"""Movement audit pass 25 round 15: SprintWind CharacterRemoving publishes the wind off (TEST ONLY).

New in pass 25: when the sprint wind owner leaves or respawns, the handler now publishes the
cleared state so HG_SprintWindActive, HG_SprintWindParts and the emitter counts read 0 at once.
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


class MovementPass25Round15Test(unittest.TestCase):
    def test_character_removing_publishes_off(self) -> None:
        w = code(SRC / "client" / "SprintWind.luau")
        start = w.index("player.CharacterRemoving:Connect")
        end = w.index("publish()\nevaluate()", start)
        fn = w[start:end]
        self.assertIn("clearHost()", fn)
        self.assertIn("active = false", fn)
        self.assertIn("galeActive = false", fn)
        self.assertIn("publish()", fn)
        self.assertLess(fn.index("galeActive = false"), fn.index("publish()"))

        def on_remove(owner, character, state):
            if owner == character:
                state.update({"host": None, "active": False, "galeActive": False})
                state["published_active"] = state["active"]
                state["published_parts"] = 0
            return state

        out = on_remove("c", "c", {"host": "HG_SprintWind", "active": True, "galeActive": True})
        self.assertIsNone(out["host"])
        self.assertFalse(out["published_active"])
        self.assertEqual(0, out["published_parts"])

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "SprintWind.luau").read_bytes(),
            (MAP / "Client" / "SprintWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
