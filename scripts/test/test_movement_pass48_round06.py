"""Movement audit pass 48 round 06: MoveStride.writeLeg requires table joints, baseC0 and anchors (TEST ONLY)."""

from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


class MovementPass48Round06Test(unittest.TestCase):
    def test_round_guards(self) -> None:
        s = code(SRC / "client/MoveStride.luau")
        fn = s[s.index("local function writeLeg"):s.index("local function frame(dt)")]
        guard = 'if type(entry.joints) ~= "table" or type(entry.baseC0) ~= "table" or (entry.anchors ~= nil and type(entry.anchors) ~= "table") then return end'
        self.assertIn(guard, fn)
        self.assertLess(fn.index('if type(entry) ~= "table" or type(key) ~= "string" then return end'), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("local joint = entry.joints[key]"))
        self.assertLess(fn.index(guard), fn.index("local anchor = entry.anchors and entry.anchors[key]"))
        def writable(entry):
            if not isinstance(entry, dict):
                return "safe"
            if not isinstance(entry.get("joints"), dict) or not isinstance(entry.get("baseC0"), dict) or (entry.get("anchors") is not None and not isinstance(entry.get("anchors"), dict)):
                return "safe"
            return "ok"
        self.assertEqual("safe", writable({"joints": "bad", "baseC0": {}}))
        self.assertEqual("safe", writable({"joints": {}, "baseC0": {}, "anchors": 5}))
        self.assertEqual("ok", writable({"joints": {}, "baseC0": {}, "anchors": {}}))

    def test_map_copy_and_baseline(self) -> None:
        self.assertEqual((SRC / "client/MoveStride.luau").read_bytes(), (MAP / "Client/MoveStride.luau").read_bytes())
        result = subprocess.run(["python3", "scripts/baseline.py", "verify"], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)


if __name__ == "__main__":
    unittest.main()
