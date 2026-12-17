"""Pass 19 round 12: PickaxeJuiceClient.shake sanitizes its shake seconds and amplitude."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass19Round12Test(unittest.TestCase):
    def test_shake_sanitizes_row_seconds_and_amplitude(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        sec = "local rowSeconds = tonumber(rawRow and rawRow.seconds) or (if heavy then 0.20 else 0.12)"
        secguard = "if rowSeconds ~= rowSeconds or rowSeconds <= 0 or math.abs(rowSeconds) == math.huge then"
        amp = "local rowAmplitude = tonumber(rawRow and rawRow.amplitude) or (if heavy then 0.16 else 0.06)"
        ampguard = "if rowAmplitude ~= rowAmplitude or math.abs(rowAmplitude) == math.huge then"
        loop = "while os.clock() - started < rowSeconds do"
        for piece in (sec, secguard, amp, ampguard, loop, "local a = rowAmplitude * k"):
            self.assertIn(piece, fn)
        self.assertNotIn("row.seconds", fn)
        self.assertNotIn("row.amplitude", fn)
        self.assertLess(fn.index(sec), fn.index(secguard))
        self.assertLess(fn.index(amp), fn.index(ampguard))
        self.assertLess(fn.index(ampguard), fn.index(loop))


if __name__ == "__main__":
    unittest.main()
