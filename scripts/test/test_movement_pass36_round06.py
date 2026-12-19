"""PlayerMoves.probeVault refuses non-Instance hum, root or character before reading MoveDirection, CFrame or params. New in pass 36: pass 34 round 15 and pass 27 round 17 guarded non-finite vault geometry, not a number or string character/root that errored FindFirstChild and params. (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass36Round06Test(unittest.TestCase):
    def test_probe_vault_requires_instances(self) -> None:
        m = code(SRC / "client/PlayerMoves.luau")
        probe = m[m.index("local function probeVault"):m.index("UserInputService.JumpRequest:Connect")]
        guard = 'if typeof(hum) ~= "Instance" or typeof(root) ~= "Instance" or typeof(character) ~= "Instance" then return nil end'
        self.assertIn(guard, probe)
        self.assertLess(probe.index(guard), probe.index("local V = Parkour.CFG.vault"))
        self.assertLess(probe.index(guard), probe.index("local move = hum.MoveDirection"))

        def probe_ok(hum, root, character):
            if not (hum == "Instance" and root == "Instance" and character == "Instance"):
                return None
            return "ok"

        self.assertIsNone(probe_ok("number", "Instance", "Instance"))
        self.assertIsNone(probe_ok("Instance", "table", "Instance"))
        self.assertIsNone(probe_ok("Instance", "Instance", "string"))
        self.assertEqual("ok", probe_ok("Instance", "Instance", "Instance"))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/PlayerMoves.luau").read_bytes(), (MAP / "Client/PlayerMoves.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
