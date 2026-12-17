"""Pass 5 round 16: PickaxeClient.refresh hides the notice when the body is missing."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass5Round16Test(unittest.TestCase):
    def test_refresh_hides_notice_without_body(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        self.assertIn("notice.Visible = false", fn)
        self.assertLess(fn.index("notice.Visible = false"), fn.index("return"))
        self.assertLess(fn.index("notice.Visible = false"), fn.index("sweep(char)"))


if __name__ == "__main__":
    unittest.main()
