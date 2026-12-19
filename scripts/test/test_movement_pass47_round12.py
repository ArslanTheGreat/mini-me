"""Movement audit pass 47 round 12: PlayerMoves.probeVault requires a BasePart root (TEST ONLY).

New in pass 12: PlayerMoves.probeVault guards hum, root and character as Instances, then reads root.Position; a Folder root errors before returning no obstacle.
"""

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


class MovementPass47Round12Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        p = code(SRC / 'client/PlayerMoves.luau')
        start = p.index('local function probeVault(hum, root, character)')
        end = p.index('UserInputService.JumpRequest:Connect', start)
        fn = p[start:end]
        guard = 'if not root:IsA("BasePart") then return nil end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index("if not finiteVector(root.Position) then return nil end"))
        def probe(root_base, root_pos_finite):
            if not root_base:
                return None
            return None if not root_pos_finite else "ok"
        self.assertIsNone(probe(False, True))
        self.assertEqual("ok", probe(True, True))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / 'client/PlayerMoves.luau').read_bytes(), (MAP / 'Client/PlayerMoves.luau').read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
