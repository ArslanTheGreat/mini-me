"""Pass 33 round 20: PickaxeJuiceClient.ensurePool destroys the surviving old pooled parts before a rebuild.

New in pass 33: pass 6 rounds 15 and 17 rebuilt a broken pool without removing the old surviving parts in the same folder."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass33Round20Test(unittest.TestCase):
    def test_round_20_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function ensurePool()"):code.index("local made = { folder = folder")]
        self.assertIn("local old = hitPool", fn)
        for line in ("old.flash.part:Destroy()", "for _, slot in ipairs(old.chips or {}) do", "for _, slot in ipairs(old.numbers or {}) do", "for _, slot in ipairs(old.slash or {}) do", "for _, slot in ipairs(old.sparks or {}) do"):
            self.assertIn(line, fn)
        self.assertLess(fn.index("local old = hitPool"), fn.index("old.flash.part:Destroy()"))


if __name__ == "__main__":
    unittest.main()
