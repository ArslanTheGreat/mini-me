"""Pass 34 round 5: PickaxeJuiceClient.flash refuses non-number flashSize"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round05Test(unittest.TestCase):
    def test_round_05_flash_size(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function flash(at: Vector3, colour: Color3)"):code.index("local function chips(at: Vector3, colour: Color3)")]
        guard = 'if type(rawFlashSize) ~= "number" and type(rawFlashSize) ~= "string" then'
        self.assertIn('local rawFlashSize = rawget(CONFIG, "flashSize")', fn)
        self.assertIn(guard, fn)
        self.assertIn('CONFIG["flashSize"] = nil', fn)
        read = "local flashSize = tonumber(CONFIG.flashSize) or 1.6"
        self.assertIn(read, fn)
        self.assertLess(fn.index("rawFlashSize"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
