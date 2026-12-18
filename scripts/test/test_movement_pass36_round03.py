"""Parkour.step clears a corrupted non-table state.vaultDir before copying it into state.dir. New in pass 36: pass 35 guarded wallNormal, canVault and stored step operands, not a non-table vaultDir; a string vaultDir became state.dir and was returned in the plan. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round03Test(unittest.TestCase):
    def test_vault_branch_clears_non_table_vault_dir(self) -> None:
        p = code(SRC / "shared/Parkour.luau")
        block = p[p.index('elseif state.mode == "vault" then'):p.index('elseif state.mode == "dash" then')]
        guard = 'if type(state.vaultDir) ~= "table" then state.vaultDir = nil end'
        self.assertIn(guard, block)
        self.assertLess(block.index(guard), block.index("if state.vaultDir then"))
        self.assertLess(block.index(guard), block.index("state.dir = state.vaultDir"))

        def clean(vault_dir):
            if not isinstance(vault_dir, dict):
                return None
            return vault_dir

        self.assertIsNone(clean("bad"))
        self.assertIsNone(clean(5))
        self.assertEqual({"x": 1, "z": 0}, clean({"x": 1, "z": 0}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "shared/Parkour.luau").read_bytes(), (MAP / "Shared/Parkour.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
