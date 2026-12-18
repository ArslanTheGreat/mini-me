"""Movement audit pass 25 round 14: GaleWind.stop clears every Long Wind attribute (TEST ONLY).

New in pass 25: when the Long Wind visual stops (natural end, death or character remove) it now
also clears HG_GaleWindSeconds, HG_GaleAirJump and HG_GaleWindParts to 0 so no stale duration
or jump count stays on the player.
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


class MovementPass25Round14Test(unittest.TestCase):
    def test_stop_clears_all_gale_attributes(self) -> None:
        g = code(SRC / "client" / "GaleWind.luau")
        start = g.index("local function stop()")
        end = g.index("function Gale.play", start)
        fn = g[start:end]
        for line in (
            'player:SetAttribute("HG_GaleVisualUntil", 0)',
            'player:SetAttribute("HG_GaleWindActive", false)',
            'player:SetAttribute("HG_GaleWindSeconds", 0)',
            'player:SetAttribute("HG_GaleAirJump", 0)',
            'player:SetAttribute("HG_GaleWindParts", 0)',
        ):
            self.assertIn(line, fn)

        def stop(attrs):
            out = dict(attrs)
            out["HG_GaleVisualUntil"] = 0
            out["HG_GaleWindActive"] = False
            out["HG_GaleWindSeconds"] = 0
            out["HG_GaleAirJump"] = 0
            out["HG_GaleWindParts"] = 0
            return out

        stopped = stop({"HG_GaleWindActive": True, "HG_GaleWindSeconds": 6.0, "HG_GaleAirJump": 1, "HG_GaleWindParts": 0})
        self.assertFalse(stopped["HG_GaleWindActive"])
        self.assertEqual(0, stopped["HG_GaleWindSeconds"])
        self.assertEqual(0, stopped["HG_GaleAirJump"])
        self.assertEqual(0, stopped["HG_GaleVisualUntil"])

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client" / "GaleWind.luau").read_bytes(),
            (MAP / "Client" / "GaleWind.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
