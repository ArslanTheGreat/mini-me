"""Pass 24 round 1: PickaxeJuiceClient.shake neutralizes a non-table shake row."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass24Round01Test(unittest.TestCase):
    def test_shake_row_must_be_a_table(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        raw = "local rawRow = if heavy then CONFIG.shakeHeavy else CONFIG.shakeLight"
        guard = 'if rawRow ~= nil and type(rawRow) ~= "table" then'
        clear = "rawRow = nil"
        sec = "local rowSeconds = tonumber(rawRow and rawRow.seconds) or (if heavy then 0.20 else 0.12)"
        amp = "local rowAmplitude = tonumber(rawRow and rawRow.amplitude) or (if heavy then 0.16 else 0.06)"
        for line in (raw, guard, clear, sec, amp):
            self.assertIn(line, fn)
        self.assertLess(fn.index(raw), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(clear))
        self.assertLess(fn.index(clear), fn.index(sec))
        self.assertLess(fn.index(sec), fn.index(amp))

    def test_shake_has_no_bare_row_field_reads(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        self.assertNotIn("rawRow.seconds", fn.replace("rawRow and rawRow.seconds", ""))
        self.assertNotIn("rawRow.amplitude", fn.replace("rawRow and rawRow.amplitude", ""))


if __name__ == "__main__":
    unittest.main()
