"""Pass 19 round 11: PickaxeJuiceClient.flash sanitizes flash seconds and size before use."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round11Test(unittest.TestCase):
    def test_flash_sanitizes_seconds_and_size(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function flash(at: Vector3, colour: Color3)"):code.index("local function chips(at: Vector3, colour: Color3)")]
        sec = "local flashSeconds = tonumber(CONFIG.flashSeconds) or 0.18"
        secguard = "if flashSeconds ~= flashSeconds or flashSeconds <= 0 or math.abs(flashSeconds) == math.huge then"
        size = "local flashSize = tonumber(CONFIG.flashSize) or 1.6"
        sizeguard = "if flashSize ~= flashSize or flashSize <= 0 or math.abs(flashSize) == math.huge then"
        for piece in (sec, secguard, size, sizeguard):
            self.assertIn(piece, fn)
        self.assertEqual(fn.count("CONFIG.flashSize"), 1)
        self.assertEqual(fn.count("CONFIG.flashSeconds"), 1)
        self.assertLess(fn.index(sec), fn.index(secguard))
        self.assertLess(fn.index(size), fn.index(sizeguard))
        self.assertLess(fn.index(sizeguard), fn.index("local slot = ensurePool().flash"))


if __name__ == "__main__":
    unittest.main()
