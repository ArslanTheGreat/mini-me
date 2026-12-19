"""Pass 21 round 3: PickaxeClip.sampleR6Keys sanitizes corrupted key angle fields."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass21Round03Test(unittest.TestCase):
    def test_sample_keys_sanitize_angles(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeClip.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function sampleR6Keys(keys, time: number)"):code.index("function PickaxeClip.sampleR6(time: number)")]
        helper = "local function angle(value)"
        read = "local n = tonumber(value)"
        guard = "if not n or n ~= n or math.abs(n) == math.huge then"
        for line in (helper, read, guard):
            self.assertIn(line, fn)
        self.assertLess(fn.index(helper), fn.index("local function row(k)"))
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index("return 0"))
        for line in (
            "pitch = math.clamp(angle(k.RightShoulder), -PickaxeClip.PITCH_CAP_DEG, PickaxeClip.PITCH_CAP_DEG)",
            "roll = angle(k.RightShoulderRoll)",
            "rootPitch = math.clamp(angle(k.Waist), -PickaxeClip.ROOT_CAP_DEG, PickaxeClip.ROOT_CAP_DEG)",
            "twist = angle(k.Waist)",
            "shoulder = angle(k.RightShoulder)",
            "elbow = angle(k.RightElbow)",
            "waist = angle(k.Waist)",
        ):
            self.assertIn(line, fn)

if __name__ == "__main__":
    unittest.main()
