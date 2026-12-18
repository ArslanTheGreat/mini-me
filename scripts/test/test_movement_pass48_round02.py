"""Movement audit pass 48 round 02: StancePoseRunner.restorePose requires table wrote, joints and baseC0 (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round02Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/StancePoseRunner.luau")
        fn = s[s.index("local function restorePose"):s.index("local function pivotRotate")]
        guard = 'if type(entry.wrote) ~= "table" or type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" then entry.wrote = {}; entry.active = false; entry.stance = "stand"; return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(entry) ~= "table" then return end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("for key in pairs(entry.wrote)"))
        def restore(entry):
            if not isinstance(entry, dict):
                return "safe"
            if not isinstance(entry.get("wrote"), dict) or not isinstance(entry.get("joints"), dict) or not isinstance(entry.get("baseC0"), dict):
                entry["wrote"] = {}
                entry["active"] = False
                entry["stance"] = "stand"
                return "safe"
            return "ok"
        self.assertEqual("safe", restore({"wrote": "bad", "joints": {}, "baseC0": {}}))
        self.assertEqual("safe", restore({"wrote": {}, "joints": 5, "baseC0": {}}))
        self.assertEqual("ok", restore({"wrote": {}, "joints": {}, "baseC0": {}}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/StancePoseRunner.luau").read_bytes(), (MAP / "Client/StancePoseRunner.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
