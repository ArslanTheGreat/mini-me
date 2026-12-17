"""Pass 7 round 12: PickaxeClient.refresh hides the notice on a dead Humanoid."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round12Test(unittest.TestCase):
    def test_refresh_hides_notice_when_dead(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        self.assertIn('local hum = char and char:FindFirstChildOfClass("Humanoid")', fn)
        self.assertIn('if not char or not hum or (type(hum.Health) == "number" and hum.Health <= 0) then', fn)
        self.assertIn("notice.Visible = false", fn)
        self.assertLess(fn.index("if not char or not hum"), fn.index("notice.Visible = false"))


if __name__ == "__main__":
    unittest.main()
