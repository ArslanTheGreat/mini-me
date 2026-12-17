"""Pass 13 round 15: PickaxeSwing.playR6 rejects a non-number Health before comparing."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round15Test(unittest.TestCase):
    def test_non_number_health_refused(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau").read_text(encoding="utf-8"))
        play = code[code.index("function PickaxeSwing.playR6(character, kind, onImpact)"):code.index("function PickaxeSwing.play(character, kind, onImpact)")]
        self.assertIn('if hum and type(hum.Health) ~= "number" then', play)
        self.assertIn('if not hum or hum.Health <= 0 then', play)
        self.assertLess(play.index('if hum and type(hum.Health) ~= "number" then'), play.index('if not hum or hum.Health <= 0 then'))


if __name__ == "__main__":
    unittest.main()
