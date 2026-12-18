"""World pass 11 round 10: UltimateCinema.play rejects a non-number, non-string seconds option.

Fresh fault: opts.seconds went straight to tonumber, so a table, boolean or Instance seconds
errored before the playing and character checks instead of falling back to the default span.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateCinema.luau"


class T(unittest.TestCase):
    def test_seconds_option_is_type_guarded_before_tonumber(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Cinema.play("):s.index("if playing then")]
            self.assertIn("local rawSeconds = opts.seconds", block, str(p))
            guard = 'if type(rawSeconds) ~= "number" and type(rawSeconds) ~= "string" then\n\t\trawSeconds = nil\n\tend'
            self.assertIn(guard, block, str(p))
            self.assertIn("seconds = tonumber(opts.seconds) or Cinema.SECONDS", block, str(p))
            self.assertIn("if rawSeconds == nil then", block, str(p))
            self.assertLess(block.index("opts.seconds"), block.index(guard), str(p))
            self.assertLess(block.index(guard), block.index("if rawSeconds == nil then"), str(p))
            self.assertLess(block.index("if rawSeconds == nil then"), block.index("seconds = tonumber(opts.seconds) or Cinema.SECONDS"), str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
