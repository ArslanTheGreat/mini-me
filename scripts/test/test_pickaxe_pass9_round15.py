"""Pass 9 round 15: MiningService.onPrompt sanitizes Pick requirements and the player's pick level."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass9Round15Test(unittest.TestCase):
    def test_prompt_tier_gate_sanitizes_values(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/MiningService.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function onPrompt(player, model, quiet)"):code.index("local function seamModels()")]
        self.assertIn("local need = tonumber(model:GetAttribute('Pick')) or 1", fn)
        self.assertIn("need = math.max(1, math.floor(need))", fn)
        self.assertIn("local pick = tonumber(profile.pick) or 1", fn)
        self.assertIn("if not (pick >= 1) then", fn)
        self.assertIn("pick = math.floor(pick)", fn)
        self.assertIn("profile = { pick = pick }", fn)
        self.assertIn("if (profile.pick or 1) < need then", fn)
        self.assertNotIn("if pick < need then", fn)
        self.assertLess(fn.index("pick = math.floor(pick)"), fn.index("if (profile.pick or 1) < need then"))
        self.assertLess(fn.index("profile = { pick = pick }"), fn.index("if (profile.pick or 1) < need then"))
        # Pass 44 round 17 (source commit 15154081): Config.picks is read into picks and guarded before lookup.
        self.assertIn("local picks = Config.picks", fn)
        self.assertIn("local picked = picks[need]", fn)
        self.assertLess(fn.index("if (profile.pick or 1) < need then"), fn.index("local picked = picks[need]"))


if __name__ == "__main__":
    unittest.main()
