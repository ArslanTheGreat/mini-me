import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round16(unittest.TestCase):
    def test_round_16(self):
        self.assertIn('MUTE_END_LINE_CLEARED=1', cap("real-proof.log"), "missing MUTE_END_LINE_CLEARED=1")
        self.assertIn('MUTE_END_STATE_IDLE=1', cap("real-proof.log"), "missing MUTE_END_STATE_IDLE=1")
        self.assertIn('MUTE_BED_RESTORED=1', cap("real-proof.log"), "missing MUTE_BED_RESTORED=1")
        self.assertIn('MUTE_BED_PLAYING_AGAIN=1', cap("real-proof.log"), "missing MUTE_BED_PLAYING_AGAIN=1")
        self.assertIn('MUTE_BED_VOLUME_RESTORED=1', cap("real-proof.log"), "missing MUTE_BED_VOLUME_RESTORED=1")


if __name__ == "__main__":
    unittest.main()
