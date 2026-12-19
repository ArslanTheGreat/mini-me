"""Pass 21 round 10: PickaxeJuiceClient.ensurePool sanitizes the number label TextSize."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round10Test(unittest.TestCase):
    def test_pool_number_size_finite(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensurePool()"):code.index("local function close(list)")]
        read = "local poolNumberSize = math.clamp(finiteNumber(CONFIG.numberSize, 26), 8, 72)"
        write = "label.TextSize = poolNumberSize"
        self.assertIn(read, fn)
        self.assertIn(write, fn)
        self.assertLess(fn.index(read), fn.index(write))
        self.assertNotIn("label.TextSize = CONFIG.numberSize", fn)

if __name__ == "__main__":
    unittest.main()
