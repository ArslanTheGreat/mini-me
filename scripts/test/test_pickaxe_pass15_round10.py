"""Pass 15 round 10: PickaxeSwing.camShake clears the current Humanoid camera offset after a replacement."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round10Test(unittest.TestCase):
    def test_cam_shake_clears_replacement_humanoid(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local camShakeToken = {}"):code.index("local function fireImpact(character, state)")]
        old = "if camShakeToken[character] == token and humanoid.Parent then\n\t\t\thumanoid.CameraOffset = Vector3.zero\n\t\tend"
        guard = "if camShakeToken[character] == token and currentHum and currentHum ~= humanoid and currentHum.Parent then"
        self.assertIn(old, fn)
        self.assertIn('local currentHum = character:FindFirstChildOfClass("Humanoid")', fn)
        self.assertIn(guard, fn)
        block = fn[fn.index(guard):fn.index("end)", fn.index(guard))]
        self.assertIn("currentHum.CameraOffset = Vector3.zero", block)
        self.assertLess(fn.index(old), fn.index('local currentHum = character:FindFirstChildOfClass("Humanoid")'))
        self.assertLess(fn.index('local currentHum = character:FindFirstChildOfClass("Humanoid")'), fn.index(guard))


if __name__ == "__main__":
    unittest.main()
