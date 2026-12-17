"""Pass 21 round 7: PickaxeJuice summaries sanitize sparkCount before formatting."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round07Test(unittest.TestCase):
    def test_summaries_sanitize_spark_count(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau").read_text(encoding="utf-8"))
        helper = "local function sparkCount(): number"
        read = "local n = tonumber(PickaxeJuice.CONFIG.sparkCount)"
        guard = "if not n or n ~= n or math.abs(n) == math.huge then"
        ret = "return math.max(0, math.floor(n))"
        for line in (helper, read, guard, ret):
            self.assertIn(line, code)
        self.assertLess(code.index(helper), code.index("function PickaxeJuice.fxSummary()"))
        self.assertLess(code.index(read), code.index(guard))
        self.assertLess(code.index(guard), code.index("return 0"))
        fx = code[code.index("function PickaxeJuice.fxSummary()"):code.index("PickaxeJuice.STAGE_FEEL = {")]
        feel = code[code.index("function PickaxeJuice.feelSummary()"):code.index("function PickaxeJuice.profile(pick)")]
        self.assertIn("sparkCount()", fx)
        self.assertIn("sparkCount()", feel)
        self.assertNotIn("tonumber(PickaxeJuice.CONFIG.sparkCount) or 0", fx)
        self.assertNotIn("tonumber(PickaxeJuice.CONFIG.sparkCount) or 0", feel)

if __name__ == "__main__":
    unittest.main()
