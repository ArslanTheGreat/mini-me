"""Pass 52 round 03: PickaxeJuice profile build guards malformed ladder glow channels."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass52Round03Test(unittest.TestCase):
    def test_round_03(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("PickaxeJuice.PROFILES = {}"):code.index("PickaxeJuice.ORDER =")]
        local = "local glow = row.glow"
        guard = 'if type(glow) ~= "table"'
        reset = "row.glow = glow"
        use = "glow = Color3.fromRGB(row.glow[1], row.glow[2], row.glow[3])"
        for s in (local, guard, reset, use):
            self.assertIn(s, fn)
        self.assertLess(fn.index(local), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(use))


if __name__ == "__main__":
    unittest.main()
