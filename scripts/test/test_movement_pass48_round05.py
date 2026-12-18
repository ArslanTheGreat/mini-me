"""Movement audit pass 48 round 05: MoveStride.restore requires table joints and baseC0 before indexing (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round05Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        fn = s[s.index("local function restore(entry, writeBase: boolean)"):s.index("local function stanceAllows")]
        guard = 'if type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" then entry.wrote = {}; entry.active = false; publish(entry.character, false); return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(entry) ~= "table" then return end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("if writeBase then"))
        self.assertLess(fn.index(guard), fn.index("local joint = entry.joints[key]"))
        def restore(entry):
            if not isinstance(entry, dict):
                return "safe"
            if not isinstance(entry.get("joints"), dict) or not isinstance(entry.get("baseC0"), dict):
                entry["wrote"] = {}
                entry["active"] = False
                return "safe"
            return "ok"
        self.assertEqual("safe", restore({"joints": "bad", "baseC0": {}}))
        self.assertEqual("safe", restore({"joints": {}, "baseC0": 5}))
        self.assertEqual("ok", restore({"joints": {}, "baseC0": {}}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
