"""Pass 21 round 9: PickaxeJuiceClient.ensurePool sanitizes the flash ball Size."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round09Test(unittest.TestCase):
    def test_pool_flash_size_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensurePool()"):code.index("local function close(list)")]
        read = "local poolFlashSize = tonumber(CONFIG.flashSize) or 1.6"
        guard = "if poolFlashSize ~= poolFlashSize or poolFlashSize <= 0 or math.abs(poolFlashSize) == math.huge then"
        reset = "poolFlashSize = 1.6"
        write = "ball.Size = Vector3.new(poolFlashSize, poolFlashSize, poolFlashSize)"
        for line in (read, guard, reset, write):
            self.assertIn(line, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(reset))
        self.assertLess(fn.index(reset), fn.index(write))
        self.assertNotIn("ball.Size = Vector3.new(CONFIG.flashSize", fn)

if __name__ == "__main__":
    unittest.main()
