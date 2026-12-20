import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round15(unittest.TestCase):
    def test_round_15(self):
        self.assertIn('MUTE_BED_STOPPED=1', cap("real-proof.log"), "missing MUTE_BED_STOPPED=1")
        self.assertIn('MUTE_BED_VOLUME_ZERO=1', cap("real-proof.log"), "missing MUTE_BED_VOLUME_ZERO=1")


if __name__ == "__main__":
    unittest.main()
