"""Pass 5 round 20: Pickaxe.fit reads the fallback Head part span for HeadSpanStuds."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round20Test(unittest.TestCase):
    def test_fit_reads_fallback_head_span(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "Pickaxe.luau").read_text(encoding="utf-8"))
        fn = code[code.index("function Pickaxe.fit(tool)"):code.index("function Pickaxe.tierFor(pick)")]
        self.assertIn('local head = tool:FindFirstChild("Head")', fn)
        self.assertIn("math.max(head.Size.X, head.Size.Y, head.Size.Z)", fn)
        self.assertIn('tool:SetAttribute("HeadSpanStuds", headSpan)', fn)
        self.assertNotIn('tool:SetAttribute("HeadSpanStuds", after.Z)', fn)


if __name__ == "__main__":
    unittest.main()
