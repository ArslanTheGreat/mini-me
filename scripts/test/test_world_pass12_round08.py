"""World pass 12 round 8: RusticFinish public passes refuse to run before start.

Fresh fault: domes(), sweep() and climb() are public and used folder without a guard, so a call
before start() built parts with no parent and counted them as added.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticFinish.luau"
M = ROOT / "projects" / "hidden-gems" / "Server" / "RusticFinish.luau"


class T(unittest.TestCase):
    def test_finish_passes_guard_missing_folder(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            for name, ret in (("domes", "0"), ("sweep", ""), ("climb", "0")):
                body = s[s.index(f"function Finish.{name}("):]
                guard = "if not folder then\n" + (f"\t\treturn {ret}\n" if ret else "\t\treturn\n") + "\tend"
                body = body[:body.index(guard) + len(guard)] if guard in body else body
                self.assertIn(guard, body, f"{p} {name}")
                after = s[s.index(f"function Finish.{name}("):]
                self.assertLess(after.index(guard), after.index("workspace:", after.index(guard)), f"{p} {name}")
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
