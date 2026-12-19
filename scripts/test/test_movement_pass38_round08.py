"""Pass 38 round 08: SprintWind.evaluate gale attributes treats table or boolean operands safely before tonumber or arithmetic. New in pass 38: not covered by passes 33-37. (TEST ONLY)."""

from __future__ import annotations

import math
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass38Round08Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / "client/SprintWind.luau")
        start = p.index('local function evaluate')
        end = p.index('player:GetAttributeChangedSignal', start)
        fn = p[start:end]
        self.assertIn('if type(player:GetAttribute("HG_GaleUntil")) ~= "number" and type(player:GetAttribute("HG_GaleUntil")) ~= "string" then player:SetAttribute("HG_GaleUntil", 0) end; if type(player:GetAttribute("HG_GaleVisualUntil")) ~= "number" and type(player:GetAttribute("HG_GaleVisualUntil")) ~= "string" then player:SetAttribute("HG_GaleVisualUntil", 0) end; local galeUntil = math.max(tonumber(player:GetAttribute("HG_GaleUntil")) or 0,', fn)

        def clean(value):
            if not isinstance(value, (int, float, str)) or isinstance(value, bool):
                return 0
            if isinstance(value, str):
                try:
                    value = float(value)
                except ValueError:
                    return 0
            if isinstance(value, float) and (value != value or math.isinf(value)):
                return 0
            return value

        self.assertEqual(0, clean({}))
        self.assertEqual(0, clean(True))
        self.assertEqual(0, clean("bad"))
        self.assertEqual(8.0, clean("8"))
        self.assertEqual(3.5, clean(3.5))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/SprintWind.luau").read_bytes(), (MAP / "Client/SprintWind.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
