"""Pass 19 round 14: PickaxeJuiceClient cancels its impact frame tween on a newer hit and on reset."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round14Test(unittest.TestCase):
    def test_impact_frame_tween_is_stored_and_cancelled(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        state = code[code.index("local state = {"):code.index("local function close(list)")]
        fn = code[code.index("local function impactFrameFlash()"):code.index("local function shake(heavy: boolean)")]
        clear = code[code.index("local function clearLook()"):code.index("local function pickNow(): number")]
        self.assertIn("frameTween = nil,", state)
        cancel = "if state.frameTween then\n\t\tstate.frameTween:Cancel()\n\t\tstate.frameTween = nil\n\tend"
        play = "state.frameTween = TweenService:Create(impactFrame, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { BackgroundTransparency = 1 })\n\tstate.frameTween:Play()"
        self.assertIn(play, fn)
        self.assertIn(cancel, fn)
        self.assertNotIn("TweenService:Create(impactFrame, TweenInfo.new(seconds, Enum.EasingStyle.Quad, Enum.EasingDirection.Out), { BackgroundTransparency = 1 }):Play()", fn)
        self.assertIn("state.frameTween:Cancel()", clear)
        self.assertIn("state.frameTween = nil", clear)


if __name__ == "__main__":
    unittest.main()
