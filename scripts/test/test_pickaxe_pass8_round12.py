"""Pass 8 round 12: PickaxeJuiceClient.shake stops on death or when /shake turns off."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round12Test(unittest.TestCase):
    def test_juice_shake_stops_on_dead_or_opt_out(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(")]
        self.assertIn("player:GetAttribute(\"HG_CamShake\") ~= true", fn)
        self.assertIn("(type(humanoid.Health) == \"number\" and not (humanoid.Health > 0))", fn)
        self.assertLess(fn.index("player:GetAttribute(\"HG_CamShake\") ~= true"), fn.index("local k = 1 - (os.clock() - started) / row.seconds"))


if __name__ == "__main__":
    unittest.main()
