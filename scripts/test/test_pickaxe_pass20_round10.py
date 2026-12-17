"""Pass 20 round 10: PickaxeJuiceClient.ensurePool sanitizes the pool size config."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass20Round10Test(unittest.TestCase):
    def test_ensure_pool_sanitizes_counts(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        helper = code[code.index("local function poolCount(value, fallback, cap): number"):code.index("local function ensurePool()")]
        self.assertIn("local n = tonumber(value) or fallback", helper)
        self.assertIn("if not n or n ~= n or n <= 0 or math.abs(n) == math.huge then", helper)
        self.assertIn("return math.clamp(math.floor(n), 1, cap)", helper)
        ensure = code[code.index("local function ensurePool()"):code.index("\nensurePool()\n")]
        lines = [
            "local chipCount = poolCount(CONFIG.chipCount, 12, 32)",
            "local slashSlots = poolCount(CONFIG.slashSlots, 2, 4)",
            "local slashSegments = poolCount(CONFIG.slashSegments, 7, 16)",
            "local sparkCount = poolCount(CONFIG.sparkCount, 12, 24)",
            "for _ = 1, chipCount do",
            "for _ = 1, slashSlots do",
            "for _ = 1, slashSegments do",
            "for _ = 1, sparkCount do",
        ]
        for line in lines:
            self.assertIn(line, ensure)
        self.assertNotIn("for _ = 1, CONFIG.", ensure)
        chips = code[code.index("local function chips(at: Vector3, colour: Color3)"):code.index("local hitSoundRoot = nil")]
        self.assertIn("local chipCount = poolCount(CONFIG.chipCount, 12, 32)", chips)
        self.assertIn("for i = 1, chipCount do", chips)
        self.assertNotIn("for i = 1, CONFIG.chipCount do", chips)


if __name__ == "__main__":
    unittest.main()
