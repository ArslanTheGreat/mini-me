import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAP = ROOT / "captures" / "map-audit-pass67"


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cap(name):
    p = CAP / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


class Pass67Round06(unittest.TestCase):
    def test_round_06(self):
        self.assertIn('ABA_DOOR_A_FIRST=1', cap("real-proof.log"), "missing ABA_DOOR_A_FIRST=1")
        self.assertIn('ABA_DOOR_B_SECOND=1', cap("real-proof.log"), "missing ABA_DOOR_B_SECOND=1")
        self.assertIn('ABA_DOOR_A_LAST=1', cap("real-proof.log"), "missing ABA_DOOR_A_LAST=1")
        self.assertIn('ABA_NOTE_DOOR=A', cap("real-proof.log"), "missing ABA_NOTE_DOOR=A")


if __name__ == "__main__":
    unittest.main()
