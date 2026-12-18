"""Pass 27 round 12: PickaxeJuiceClient.clearLook sanitizes the slash shape config before the arc reset."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass27Round12Test(unittest.TestCase):
    def test_clear_look_sanitizes_slash_shape(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function clearLook()"):code.index("local function pickNow()")]
        length = "CONFIG.slashLength = math.max(0.05, finiteNumber(CONFIG.slashLength, 0.74))"
        thickness = "CONFIG.slashThickness = math.max(0.01, finiteNumber(CONFIG.slashThickness, 0.16))"
        depth = "CONFIG.slashDepth = math.max(0.01, finiteNumber(CONFIG.slashDepth, 0.12))"
        size = "arc.Size = Vector3.new(CONFIG.slashLength, CONFIG.slashThickness, CONFIG.slashDepth)"
        for line in (length, thickness, depth, size):
            self.assertIn(line, fn)
        self.assertLess(fn.index(length), fn.index(size))
        self.assertLess(fn.index(thickness), fn.index(size))
        self.assertLess(fn.index(depth), fn.index(size))


if __name__ == "__main__":
    unittest.main()
