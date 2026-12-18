"""Pass 8 round 11: PickaxeSwing.camShake cancels an old shake on release or death."""
from __future__ import annotations
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass8Round11Test(unittest.TestCase):
    def test_cam_shake_token_guards(self) -> None:
        code = code_only((ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local camShakeToken = {}"):code.index("local function fireImpact(character, state)")]
        release = code[code.index("function PickaxeSwing.release(character)"):code.index("function PickaxeSwing.attach(tool, character)")]
        self.assertIn("camShakeToken[character] = (camShakeToken[character] or 0) + 1", fn)
        self.assertIn("local token = camShakeToken[character]", fn)
        self.assertIn("if camShakeToken[character] ~= token or not live", fn)
        # Pickaxe pass 29 (99c4d0da): read Health once into liveHealth and reject non-finite or dead Health before the shake.
        self.assertIn("type(liveHealth) ~= \"number\" or liveHealth ~= liveHealth or math.abs(liveHealth) == math.huge or (type(live.Health) == \"number\" and not (live.Health > 0))", fn)
        self.assertIn("if camShakeToken[character] == token and humanoid.Parent then", fn)
        self.assertIn("camShakeToken[character] = (camShakeToken[character] or 0) + 1", release)


if __name__ == "__main__":
    unittest.main()
