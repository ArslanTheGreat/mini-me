import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round03(unittest.TestCase):
    def test_round_03(self):
        self.assertIn('CARD_OPEN_AT_END=1', cap("real-proof.log"), "missing CARD_OPEN_AT_END=1")
        self.assertIn('CARD_END_NOTE_EMPTY=1', cap("real-proof.log"), "missing CARD_END_NOTE_EMPTY=1")
        self.assertIn('CARD_END_NO_WAIT1=1', cap("real-proof.log"), "missing CARD_END_NO_WAIT1=1")


if __name__ == "__main__":
    unittest.main()
