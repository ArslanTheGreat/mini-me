"""Map pass 23 round 18: OreBreak.tumble divides by raw seconds, so a zero, NaN or infinite value freezes the slab tween."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BRK = ROOT / 'projects/hidden-gems/Server/Top/OreBreak.luau'
class MapPass23Round18(unittest.TestCase):
    def test_tumble_seconds_guard(self) -> None:
        s = BRK.read_text(encoding="utf-8")
        self.assertIn('local stepSeconds = if type(seconds) == "number" and seconds == seconds and seconds > 0 and seconds ~= math.huge then seconds else TUMBLE', s)
        self.assertIn('local t = (os.clock() - start) / stepSeconds', s)
