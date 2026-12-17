"""Pass 7 round 13: PickaxeClient.tierNow rejects a NaN tier."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass7Round13Test(unittest.TestCase):
    def test_tier_now_sanitizes_nan(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function tierNow(): number"):code.index("local function studs(size: Vector3): string")]
        self.assertIn('if type(t) ~= "number" or not (t >= 1) then', fn)
        self.assertNotIn("or t < 1", fn)


if __name__ == "__main__":
    unittest.main()
