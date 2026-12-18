"""World pass 10 round 7: UltimateCinema.play guards a non-table opts argument.

Fresh fault: play did opts = opts or {} then read opts.seconds, so Cinema.play(5) or a string
errored before the playing/root checks instead of running with the default cinematic values.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "UltimateCinema.luau"
M = ROOT / "projects" / "hidden-gems" / "Client" / "UltimateCinema.luau"


class T(unittest.TestCase):
    def test_opts_is_normalized_to_a_table(self):
        for p in (B, M):
            s = p.read_text(encoding="utf-8")
            block = s[s.index("function Cinema.play("):s.index("if playing then")]
            self.assertIn('if type(opts) ~= "table" then', block, str(p))
            self.assertIn("opts = {}", block, str(p))
            self.assertLess(block.index('if type(opts) ~= "table" then'), block.index("opts.seconds"), str(p))
            self.assertIn("opts = opts or {}", block, str(p))
        self.assertEqual(B.read_text(encoding="utf-8"), M.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
