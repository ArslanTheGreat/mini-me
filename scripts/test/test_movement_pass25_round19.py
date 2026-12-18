"""Movement audit pass 25 round 19: Parkour.clear resets energy, dash uses, grounding and direction (TEST ONLY).

New in pass 25: the respawn, death and leave wipe now restores boost energy to 1, dash uses to
the configured count, wasGrounded to true and the direction to forward, so a fresh life no
longer starts with an empty boost, spent dashes or a stale grounding edge.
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


class MovementPass25Round19Test(unittest.TestCase):
    def test_clear_resets_energy_uses_grounding_and_dir(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        start = p.index("function Parkour.clear")
        end = p.index("local function unit", start)
        fn = p[start:end]
        self.assertIn("state.energy = 1", fn)
        self.assertIn("state.uses = Parkour.CFG.dash.uses", fn)
        self.assertIn("state.wasGrounded = true", fn)
        self.assertIn("state.dir = { x = 0, z = -1 }", fn)
        self.assertLess(fn.index("state.speed = Parkour.CFG.walk"), fn.index("state.energy = 1"))

        def clear(state, walk=18, dash_uses=2):
            state = dict(state)
            for key in ("dash", "roll", "vault", "wallrun", "slide"):
                state["cooldown"][key] = 0
            state["mode"] = "ground"
            state["t"] = 0
            state["height"] = 0
            state["speed"] = walk
            state["energy"] = 1
            state["uses"] = dash_uses
            state["wasGrounded"] = True
            state["dir"] = {"x": 0, "z": -1}
            state["boosting"] = False
            state["ended"] = None
            state["phase"] = None
            state["stance"] = "stand"
            state["climbTop"] = None
            state["climbDistance"] = None
            state["climbNormal"] = None
            state["vaultHeight"] = None
            state["vaultDir"] = None
            return state

        spent = {
            "mode": "vault", "t": 0.2, "height": 4, "speed": 26, "energy": 0.0, "uses": 0,
            "wasGrounded": False, "dir": {"x": 1, "z": 0}, "boosting": True, "ended": "vault",
            "phase": None, "stance": "crouch", "climbTop": 3, "climbDistance": 1, "climbNormal": {"x": 0, "y": 0, "z": 1},
            "vaultHeight": 2, "vaultDir": {"x": 1, "z": 0},
            "cooldown": {"dash": 1, "roll": 1, "vault": 1, "wallrun": 1, "slide": 1},
        }
        out = clear(spent)
        self.assertEqual(1, out["energy"])
        self.assertEqual(2, out["uses"])
        self.assertTrue(out["wasGrounded"])
        self.assertEqual({"x": 0, "z": -1}, out["dir"])
        self.assertEqual(18, out["speed"])
        self.assertEqual(0, out["cooldown"]["dash"])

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
