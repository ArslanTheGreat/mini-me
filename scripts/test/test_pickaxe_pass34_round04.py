"""Pass 34 round 4: PickaxeJuiceClient.flash refuses non-number flashSeconds"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round04Test(unittest.TestCase):
    def test_round_04_flash_seconds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function flash(at: Vector3, colour: Color3)"):code.index("local function chips(at: Vector3, colour: Color3)")]
        guard = 'if type(rawFlashSeconds) ~= "number" and type(rawFlashSeconds) ~= "string" then'
        self.assertIn('local rawFlashSeconds = rawget(CONFIG, "flashSeconds")', fn)
        self.assertIn(guard, fn)
        self.assertIn('CONFIG["flashSeconds"] = nil', fn)
        read = "local flashSeconds = tonumber(CONFIG.flashSeconds) or 0.18"
        self.assertIn(read, fn)
        self.assertLess(fn.index("rawFlashSeconds"), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(read))


if __name__ == "__main__":
    unittest.main()
