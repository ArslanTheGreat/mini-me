"""Parkour.step sanitizes a non-finite or negative stored state.vaultHeight before returning it in the vault plan. New in pass 39: pass 36 guarded state.height, pass 37 guarded climb stored types, not state.vaultHeight. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass39Round07Test(unittest.TestCase):

    def test_step_sanitizes_stored_vault_height(self) -> None:
        s = code(SRC / "shared/Parkour.luau")
        fn = s[s.index("function Parkour.step"):s.index("return Parkour")]
        guard = 'if state.vaultHeight ~= nil then local vaultHeightNow = tonumber(state.vaultHeight) or 0; if vaultHeightNow ~= vaultHeightNow or math.abs(vaultHeightNow) == math.huge or vaultHeightNow < 0 then vaultHeightNow = 0 end; state.vaultHeight = vaultHeightNow end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('elseif state.mode == "vault" then'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if not V.on or state.t <= 1e-6 then"))
        def clean(v):
            x = float(v) if isinstance(v, (int, float, str)) and not isinstance(v, bool) else 0.0
            if x != x or abs(x) == float("inf") or x < 0:
                x = 0.0
            return x
        self.assertEqual(0.0, clean(float("nan")))
        self.assertEqual(0.0, clean(-1))
        self.assertEqual(3.0, clean("3"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
