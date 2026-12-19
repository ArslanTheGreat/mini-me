"""PlayerMoves.probeVault refuses a non-finite root position before the rays. New in pass 34: pass 27 round 17 validated ray hits and feetY after the casts and pass 29 guarded probeClimbWall root geometry, not the vault root position before the first ray; a NaN root position reached workspace:Raycast. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass34Round15Test(unittest.TestCase):
    def test_probe_vault_guards_root_position(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        start = m.index("local function probeVault")
        end = m.index("UserInputService.JumpRequest:Connect", start)
        fn = m[start:end]
        guard = "if not finiteVector(root.Position) then return nil end"
        self.assertIn(guard, fn)
        self.assertLess(fn.index("local function finiteVector(v)"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local move = hum.MoveDirection"))

        def finite_number(n):
            return isinstance(n, (int, float)) and n == n and abs(n) != float("inf")

        def finite_vector(v):
            return v is not None and all(finite_number(c) for c in v)

        self.assertFalse(finite_vector((float("nan"), 0, 0)))
        self.assertFalse(finite_vector((0, float("inf"), 0)))
        self.assertTrue(finite_vector((1.0, 2.0, 3.0)))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual(
            (SRC / "client/PlayerMoves.luau").read_bytes(),
            (MAP / "Client/PlayerMoves.luau").read_bytes(),
        )
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
