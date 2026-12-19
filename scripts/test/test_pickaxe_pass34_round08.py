"""Pass 34 round 8: PickaxeJuiceClient.shake refuses non-number row amplitude"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round08Test(unittest.TestCase):
    def test_round_08_shake_row_amplitude(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function shake(heavy: boolean)"):code.index("local function flash(at: Vector3, colour: Color3)")]
        read = "local rawAmplitude = rawRow and rawRow.amplitude"
        guard = 'if type(rawAmplitude) ~= "number" and type(rawAmplitude) ~= "string" then'
        self.assertIn(read, fn)
        self.assertIn(guard, fn)
        self.assertIn('rawRow["amplitude"] = nil', fn)
        target = "local rowAmplitude = tonumber(rawRow and rawRow.amplitude) or (if heavy then 0.16 else 0.06)"
        self.assertIn(target, fn)
        self.assertLess(fn.index(read), fn.index(guard))
        self.assertLess(fn.index(guard), fn.index(target))


if __name__ == "__main__":
    unittest.main()
