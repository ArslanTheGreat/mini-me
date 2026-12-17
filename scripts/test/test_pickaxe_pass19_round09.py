"""Pass 19 round 9: PickaxeJuice.trailWindow sanitizes a non-finite clip FPS."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round09Test(unittest.TestCase):
    def test_trail_window_sanitizes_fps(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function PickaxeJuice.trailWindow(): (number, number)"):code.index("function PickaxeJuice.pitch")]
        read = "local fps = tonumber(PickaxeClip.FPS) or 30"
        guard = "if fps ~= fps or fps <= 0 or math.abs(fps) == math.huge then"
        ret = "return first / fps, last / fps"
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn("fps = 30", fn[fn.index(guard):])
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(ret))


if __name__ == "__main__":
    unittest.main()
