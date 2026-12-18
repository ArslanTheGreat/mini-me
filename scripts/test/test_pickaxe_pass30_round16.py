"""Pass 30 round 16: PickaxeJuice.trailWindow refuses non-number clip FPS."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass30Round16Test(unittest.TestCase):
    def test_round_16_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.trailWindow(): (number, number)"):code.index("function PickaxeJuice.pitch")]
        guard = 'if type(PickaxeClip.FPS) ~= "number" and type(PickaxeClip.FPS) ~= "string" then'
        self.assertIn(guard, fn)
        self.assertIn("PickaxeClip.FPS = 30", fn)
        self.assertLess(fn.index(guard), fn.index("local fps = tonumber(PickaxeClip.FPS) or 30"))


if __name__ == "__main__":
    unittest.main()
